#!/usr/bin/env python3
"""Automated static and behavioral verification for AI饮食记录."""

from __future__ import annotations

import hashlib
import json
import os
import plistlib
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, quote, urlparse
from zoneinfo import ZoneInfo

PROJECT_DIR = Path(__file__).resolve().parents[1]
XML_PATH = PROJECT_DIR / "source" / "AI饮食记录.xml"
sys.path.insert(0, str(PROJECT_DIR / "source"))
import build_shortcut  # noqa: E402

SIGNED_PATH = PROJECT_DIR / build_shortcut.SIGNED_SHORTCUT_FILENAME
RELEASE_MANIFEST_PATH = PROJECT_DIR / "release-manifest.json"
FIXTURES_DIR = PROJECT_DIR / "tests" / "fixtures"

NUMERIC_PRODUCERS = {
    "is.workflow.actions.count",
    "is.workflow.actions.math",
    "is.workflow.actions.number",
    "is.workflow.actions.gettimebetweendates",
}


def find_validator_path() -> Path | None:
    configured = os.environ.get("SHORTCUTS_PLAYGROUND_VALIDATOR")
    if not configured:
        return None
    script = Path(configured).expanduser().resolve()
    return script if script.is_file() else None


VALIDATOR_PATH = find_validator_path()


def verify_utf16_token_strings(obj: Any, path: str = "") -> list[str]:
    errs: list[str] = []
    if isinstance(obj, dict):
        if obj.get("WFSerializationType") == "WFTextTokenString":
            val = obj.get("Value") or {}
            s = val.get("string", "")
            utf16_units = s.encode("utf-16-le")
            total_units = len(utf16_units) // 2
            atts = val.get("attachmentsByRange") or {}
            expected_positions: list[int] = []
            idx = 0
            for ch in s:
                u_len = len(ch.encode("utf-16-le")) // 2
                if ch == "\ufffc":
                    expected_positions.append(idx)
                idx += u_len
            actual_positions: list[int] = []
            for k in atts:
                m = re.fullmatch(r"\{(\d+),\s*(\d+)\}", k)
                if not m:
                    errs.append(f"Bad range key {k} at {path}")
                    continue
                pos, length = int(m.group(1)), int(m.group(2))
                if pos + length > total_units:
                    errs.append(f"Out of bounds {k} (len {total_units}) at {path}")
                actual_positions.append(pos)
            if sorted(expected_positions) != sorted(actual_positions):
                errs.append(
                    f"Mismatch U+FFFC {expected_positions} vs attachments {actual_positions} at {path}"
                )
        for k, v in obj.items():
            errs.extend(verify_utf16_token_strings(v, f"{path}.{k}"))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            errs.extend(verify_utf16_token_strings(v, f"{path}[{i}]"))
    return errs


def parse_iso_datetime(value: str) -> datetime:
    # Python 3.10 fromisoformat requires an offset instead of a trailing Z.
    if isinstance(value, str) and value.endswith("Z"):
        value = value[:-1] + "+00:00"
    return datetime.fromisoformat(value)


def norm_num_str(val: float | int | str) -> str:
    """Mirror Shortcuts Math(+ 0) canonical number formatting."""
    num = float(val) + 0.0
    if num.is_integer():
        return str(int(num))
    return f"{num:.12g}"


class ReferenceSimulatorV12:
    """Behavioral specification for validation and recovery; it does not execute Shortcuts actions."""

    LIMITS = {
        "calories": 10000.0,
        "protein": 500.0,
        "carbs": 1500.0,
        "fat": 500.0,
    }
    ID_RE = re.compile(build_shortcut.SAFE_ID_REGEX)
    DT_FULL_RE = re.compile(build_shortcut.ISO_DATETIME_TZ_REGEX)
    DT_DATE_RE = re.compile(build_shortcut.ISO_DATE_ONLY_REGEX)
    NUM_RE = re.compile(build_shortcut.NON_NEG_NUMBER_REGEX)
    V2_FP_RE = re.compile(build_shortcut.V2_FP_REGEX)
    LEGACY_FP_RE = re.compile(build_shortcut.LEGACY_FP_REGEX, flags=re.DOTALL)

    def __init__(
        self,
        ledger_dir: Path,
        *,
        fail_save_on_call: int | None = None,
        interrupt_after_save_on_call: int | None = None,
        fail_health_on_call: tuple[int, str] | None = None,
        run_now: datetime | None = None,
        tz_name: str = "Asia/Shanghai",
        locale_bool_style: str = "zh",
    ) -> None:
        self.ledger_dir = ledger_dir
        self.fail_save_on_call = fail_save_on_call
        self.interrupt_after_save_on_call = interrupt_after_save_on_call
        self.fail_health_on_call = fail_health_on_call
        self.tz = ZoneInfo(tz_name)
        self.run_now = run_now or datetime(2026, 12, 1, 21, 30, 0, tzinfo=self.tz)
        if self.run_now.tzinfo is None:
            self.run_now = self.run_now.replace(tzinfo=self.tz)
        self.locale_bool_style = locale_bool_style
        self.health_writes: list[dict[str, Any]] = []
        self.health_attempts = 0
        self.ledger_reads = 0
        self.ledger_saves = 0
        self.recovery_menus_shown = 0
        self.reached_menu = False
        self.reached_stage5 = False

    def _shortcuts_bool_text(self, val: Any) -> str:
        if isinstance(val, bool):
            if self.locale_bool_style == "zh":
                return "是" if val else "否"
            if self.locale_bool_style == "en":
                return "Yes" if val else "No"
            if self.locale_bool_style == "nb":
                return "Ja" if val else "Nei"
        return str(val)

    def _parse_bool_flag(self, payload: dict[str, Any], raw_text: str, key: str) -> bool:
        if key not in payload or payload[key] is None:
            return False
        t = self._shortcuts_bool_text(payload[key])
        if re.fullmatch(r"(?:1|true|yes|是|真)", t, flags=re.IGNORECASE):
            return True
        if re.fullmatch(r"(?:0|false|no|否|假)", t, flags=re.IGNORECASE):
            return False
        raw_pat = rf'"{key}"\s*:\s*(?:true|"true"|1|"1")(?=[\s,}}])'
        return re.search(raw_pat, raw_text, flags=re.IGNORECASE) is not None

    @classmethod
    def canonicalize_fp(cls, fp_raw: str) -> tuple[bool, str]:
        if fp_raw.startswith("v2|"):
            if cls.V2_FP_RE.fullmatch(fp_raw):
                return True, fp_raw
            return False, "INVALID"
        m = cls.LEGACY_FP_RE.fullmatch(fp_raw)
        if not m:
            return False, "INVALID"
        dt_str, c, p, cb, f = m.groups()
        try:
            parsed = parse_iso_datetime(dt_str)
        except ValueError:
            return False, "INVALID"
        if parsed.tzinfo is None:
            return False, "INVALID"
        ep = int(parsed.timestamp())
        return True, f"v2|{ep}|{norm_num_str(c)}|{norm_num_str(p)}|{norm_num_str(cb)}|{norm_num_str(f)}"

    def _read_ledger(self, rid: str) -> tuple[str, dict[str, Any] | None]:
        self.ledger_reads += 1
        ledger_file = self.ledger_dir / f"{rid}.json"
        if not ledger_file.exists():
            return "none", None
        try:
            data = json.loads(ledger_file.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError, OSError):
            return "corrupt", None
        if not isinstance(data, dict) or data.get("id") != rid:
            return "corrupt", None
        if not isinstance(data.get("datetime"), str) or not data["datetime"]:
            return "corrupt", None
        fingerprint = data.get("fingerprint")
        if not isinstance(fingerprint, str):
            return "corrupt", None
        state_codes = {"done": "t", "zero": "t", "pending": "p", "not_started": "n"}
        states = "".join(state_codes.get(str(data.get(key)), "?") for key in build_shortcut.STATE_KEYS)
        status = data.get("status")
        if not (
            (status == "completed" and states == "tttt")
            or (status == "in_progress" and re.fullmatch(r"t*p?n*", states))
        ):
            return "corrupt", None
        ok, canon_fp = self.canonicalize_fp(fingerprint)
        if not ok:
            return "corrupt", None
        out = dict(data)
        out["_canon_fp"] = canon_fp
        return "valid", out

    @staticmethod
    def _recovery_snapshot(ledger: dict[str, Any]) -> tuple[str, ...]:
        return (
            ledger["_canon_fp"],
            ledger["datetime"],
            ledger["status"],
            *(ledger[k] for k in build_shortcut.STATE_KEYS),
        )

    def _read_unchanged_recovery_ledger(self, record: dict[str, Any]) -> dict[str, Any] | None:
        state, ledger = self._read_ledger(record["id"])
        if state == "valid" and ledger is not None:
            if self._recovery_snapshot(ledger) == record["recovery_snapshot"]:
                return ledger
        return None

    def _save_ledger(self, rid: str, data: dict[str, Any]) -> None:
        self.ledger_saves += 1
        if self.fail_save_on_call is not None and self.ledger_saves == self.fail_save_on_call:
            raise OSError("Simulated Save File failure")
        clean = {k: v for k, v in data.items() if not k.startswith("_")}
        self.ledger_dir.mkdir(parents=True, exist_ok=True)
        (self.ledger_dir / f"{rid}.json").write_text(
            json.dumps(clean, ensure_ascii=False), encoding="utf-8"
        )
        if self.interrupt_after_save_on_call == self.ledger_saves:
            raise InterruptedError("Simulated interruption after saving ledger")

    def _write_health_sample(self, sample: dict[str, Any]) -> None:
        self.health_attempts += 1
        if self.fail_health_on_call == (self.health_attempts, "before"):
            raise InterruptedError("Simulated failure before HealthKit commit")
        self.health_writes.append(sample)
        if self.fail_health_on_call == (self.health_attempts, "after"):
            raise InterruptedError("Simulated interruption after HealthKit commit")

    @staticmethod
    def _build_label(rec: dict[str, Any], rid: str) -> str:
        meal = "" if rec.get("meal") is None else str(rec.get("meal"))
        food = "" if rec.get("food") is None else str(rec.get("food"))
        if meal and food:
            return f"{meal} - {food}"
        if meal:
            return meal
        if food:
            return food
        return rid

    def run(
        self,
        raw_text: str | None,
        *,
        menu_choice: str = "confirm",
        view_detail_first: bool = False,
        recover_choice: str = "abort",
        on_before_stage5: Any = None,
        on_recovery_menu: Any = None,
    ) -> dict[str, Any]:
        if raw_text is None or not raw_text.strip():
            return {"status": "error", "code": "empty_input"}
        if not re.match(r"^\s*\{", raw_text):
            return {"status": "error", "code": "invalid_json_brace"}
        try:
            payload = json.loads(raw_text)
        except json.JSONDecodeError:
            return {"status": "error", "code": "invalid_json"}
        if not isinstance(payload, dict):
            return {"status": "error", "code": "invalid_json_object"}
        if str(payload.get("version")) != "1":
            return {"status": "error", "code": "unsupported_version"}

        dry_run = self._parse_bool_flag(payload, raw_text, "dry_run")
        debug_timing = self._parse_bool_flag(payload, raw_text, "debug_timing")
        records = payload.get("records")
        if not isinstance(records, list) or len(records) < 1 or len(records) > 50:
            return {"status": "error", "code": "invalid_records_count"}

        seen_ids: set[str] = set()
        normalized: list[dict[str, Any]] = []
        totals = {"calories": 0.0, "protein": 0.0, "carbs": 0.0, "fat": 0.0}
        preview_counts = {"write": 0, "skip": 0, "conflict": 0, "corrupt": 0, "recover": 0}

        for rec in records:
            if not isinstance(rec, dict):
                return {"status": "error", "code": "invalid_record_type"}
            for req in build_shortcut.REQUIRED_FIELD_KEYS:
                if req not in rec or rec[req] is None or str(rec[req]) == "":
                    return {"status": "error", "code": f"missing_field:{req}"}

            vals: dict[str, float] = {}
            norm_strs: dict[str, str] = {}
            for k, max_v in self.LIMITS.items():
                raw_v = rec[k]
                if isinstance(raw_v, bool):
                    return {"status": "error", "code": f"invalid_number:{k}"}
                s_v = str(raw_v)
                if not self.NUM_RE.fullmatch(s_v):
                    return {"status": "error", "code": f"invalid_number:{k}"}
                num = float(s_v)
                if num > max_v:
                    return {"status": "error", "code": f"abnormal_value:{k}"}
                vals[k] = num
                norm_strs[k] = norm_num_str(num)
            if sum(vals.values()) <= 0:
                return {"status": "error", "code": "all_zero_macros"}

            rid = str(rec["id"])
            if not self.ID_RE.fullmatch(rid) or ".." in rid:
                return {"status": "error", "code": "invalid_id"}
            if rid in seen_ids:
                return {"status": "error", "code": "duplicate_id_in_batch"}
            seen_ids.add(rid)

            label = self._build_label(rec, rid)
            pre_state, existing = self._read_ledger(rid)

            dt_in = str(rec["datetime"])
            if self.DT_FULL_RE.fullmatch(dt_in):
                try:
                    parsed_dt = parse_iso_datetime(dt_in)
                except ValueError:
                    return {"status": "error", "code": "invalid_datetime"}
                resolved_dt = dt_in
                date_display = dt_in[:10]
            elif self.DT_DATE_RE.fullmatch(dt_in):
                date_display = dt_in
                reused = False
                if pre_state == "valid" and existing is not None:
                    stored_dt = str(existing.get("datetime", ""))
                    if stored_dt[:10] == dt_in:
                        try:
                            parsed_dt = parse_iso_datetime(stored_dt)
                            resolved_dt = stored_dt
                            reused = True
                        except ValueError:
                            return {"status": "error", "code": "invalid_stored_datetime"}
                if not reused:
                    try:
                        y, m, d = (int(x) for x in dt_in.split("-"))
                        parsed_dt = datetime(
                            y,
                            m,
                            d,
                            self.run_now.hour,
                            self.run_now.minute,
                            self.run_now.second,
                            tzinfo=self.tz,
                        )
                    except ValueError:
                        return {"status": "error", "code": "invalid_calendar_date"}
                    if parsed_dt.strftime("%Y-%m-%d") != dt_in:
                        return {"status": "error", "code": "invalid_calendar_date"}
                    resolved_dt = parsed_dt.isoformat()
            else:
                return {"status": "error", "code": "invalid_datetime"}

            epoch_sec = int(parsed_dt.timestamp())
            fp = (
                f"v2|{epoch_sec}|{norm_strs['calories']}|{norm_strs['protein']}|"
                f"{norm_strs['carbs']}|{norm_strs['fat']}"
            )
            if pre_state == "corrupt":
                action = "corrupt"
            elif pre_state == "valid" and existing is not None:
                if existing["_canon_fp"] != fp:
                    action = "conflict"
                elif existing.get("status") == "completed":
                    action = "skip"
                else:
                    action = "recover"
            else:
                action = "write"

            preview_counts[action] += 1
            if action == "write":
                for k in totals:
                    totals[k] += vals[k]

            normalized.append(
                {
                    "id": rid,
                    "datetime": resolved_dt,
                    "date_display": date_display,
                    "label": label,
                    "vals": vals,
                    "fingerprint": fp,
                    "action": action,
                    "recovery_snapshot": self._recovery_snapshot(existing) if action == "recover" else None,
                }
            )

        short_tag_map = {
            "write": "待写",
            "skip": "跳过",
            "conflict": "冲突",
            "corrupt": "损坏",
            "recover": "核查",
        }
        brief_rows: list[str] = []
        detail_rows: list[str] = ["--- 各餐完整明细 ---"]
        first_date = normalized[0]["date_display"]
        multi_date = any(x["date_display"] != first_date for x in normalized)
        summary_date = f"{first_date} 等多日" if multi_date else first_date

        for idx, (rec, item) in enumerate(zip(records, normalized), start=1):
            raw_meal = "" if rec.get("meal") is None else str(rec.get("meal"))
            brief_name = raw_meal[:8] if raw_meal else f"第{idx}餐"
            item["brief_name"] = brief_name
            cal_str = norm_num_str(item["vals"]["calories"])
            if len(brief_rows) < 3:
                brief_rows.append(f"{idx}. [{short_tag_map[item['action']]}] {brief_name} {cal_str}kcal")
            detail_rows.append(
                f"{idx}. [{item['action']}] {item['label']} (ID: {item['id']})\n"
                f"   日期: {item['date_display']} | 时间: {item['datetime']}\n"
                f"   {cal_str} kcal | 蛋白 {norm_num_str(item['vals']['protein'])} g"
            )
        if len(normalized) > 3:
            brief_rows.append(f"…另有 {len(normalized) - 3} 条，请点「查看明细」")

        compact_hdr = (
            f"日期 {summary_date}｜共{len(normalized)}条"
            f"（待写{preview_counts['write']} 跳过{preview_counts['skip']} "
            f"冲突{preview_counts['conflict'] + preview_counts['corrupt']} 待核{preview_counts['recover']}）"
            f"\n预计新增 {norm_num_str(totals['calories'])} kcal｜"
            f"蛋白 {norm_num_str(totals['protein'])} g｜碳水 {norm_num_str(totals['carbs'])} g｜"
            f"脂肪 {norm_num_str(totals['fat'])} g"
        )
        confirm_prompt = ("【预览】" if dry_run else "") + compact_hdr + "\n" + "\n".join(brief_rows)
        if not dry_run and preview_counts["write"] == len(normalized):
            confirm_prompt = (
                f"{summary_date} · {len(normalized)} 餐\n预计新增 {norm_num_str(totals['calories'])} kcal\n"
                f"蛋白质 {norm_num_str(totals['protein'])} g · 碳水 {norm_num_str(totals['carbs'])} g · "
                f"脂肪 {norm_num_str(totals['fat'])} g"
            )
        detail_sheet = compact_hdr + "\n\n" + "\n".join(detail_rows)

        if preview_counts["write"] < 1 and preview_counts["recover"] < 1:
            return {
                "status": "fast_exit",
                "preview_counts": preview_counts,
                "debug_timing": debug_timing,
                "dry_run": dry_run,
                "confirm_prompt": confirm_prompt,
                "detail_sheet": detail_sheet,
            }

        self.reached_menu = True
        viewed_detail = bool(view_detail_first)
        if menu_choice == "cancel":
            return {
                "status": "cancelled",
                "preview_counts": preview_counts,
                "totals": totals,
                "confirm_prompt": confirm_prompt,
                "detail_sheet": detail_sheet,
                "viewed_detail": viewed_detail,
            }
        if dry_run:
            return {
                "status": "dry_run_preview",
                "preview_counts": preview_counts,
                "totals": totals,
                "debug_timing": debug_timing,
                "normalized": normalized,
                "confirm_prompt": confirm_prompt,
                "detail_sheet": detail_sheet,
                "viewed_detail": viewed_detail,
            }

        if on_before_stage5 is not None:
            on_before_stage5()

        self.reached_stage5 = True
        results = {"success": 0, "skipped": 0, "conflict": 0, "failed_or_check": 0}
        written_totals = {"calories": 0.0, "protein": 0.0, "carbs": 0.0, "fat": 0.0}
        brief_res_rows: list[str] = []
        full_res_rows: list[str] = ["--- 各餐执行明细 ---"]
        for item in normalized:
            act_name = item["action"]
            if act_name == "write":
                re_state, re_existing = self._read_ledger(item["id"])
                if re_state == "corrupt":
                    act_name = "corrupt"
                elif re_state == "valid" and re_existing is not None:
                    if re_existing["_canon_fp"] != item["fingerprint"]:
                        act_name = "conflict"
                    elif re_existing.get("status") == "completed":
                        act_name = "skip"
                    else:
                        act_name = "race_block"

            if act_name == "skip":
                results["skipped"] += 1
                if len(brief_res_rows) < 3:
                    brief_res_rows.append(f"[跳过] {item['brief_name']}")
                full_res_rows.append(f"[跳过] {item['date_display']} | {item['label']} ({item['id']})")
                continue
            if act_name in ("conflict", "corrupt"):
                results["conflict"] += 1
                if len(brief_res_rows) < 3:
                    brief_res_rows.append(f"[阻止] {item['brief_name']}")
                full_res_rows.append(f"[{act_name}] {item['date_display']} | {item['label']} ({item['id']})")
                continue
            if act_name == "race_block":
                results["failed_or_check"] += 1
                if len(brief_res_rows) < 3:
                    brief_res_rows.append(f"[并发] {item['brief_name']}")
                full_res_rows.append(f"[并发保护] {item['date_display']} | {item['label']}")
                continue

            if act_name == "recover":
                if self._read_unchanged_recovery_ledger(item) is None:
                    return {"status": "error", "code": "recovery_ledger_changed"}
                self.recovery_menus_shown += 1
                if on_recovery_menu is not None:
                    on_recovery_menu()
                if recover_choice == "abort":
                    results["failed_or_check"] += 1
                    if len(brief_res_rows) < 3:
                        brief_res_rows.append(f"[核查] {item['brief_name']}")
                    full_res_rows.append(f"[待核查] {item['date_display']} | {item['label']} (暂缓恢复)")
                    continue
                ledger = self._read_unchanged_recovery_ledger(item)
                if ledger is None:
                    return {"status": "error", "code": "recovery_ledger_changed"}
                ledger["fingerprint"] = item["fingerprint"]
                target = "done" if recover_choice == "resume_not_started_only" else "not_started"
                for sk in build_shortcut.STATE_KEYS:
                    if ledger.get(sk) == "pending":
                        ledger[sk] = target
            else:
                ledger = {
                    "id": item["id"],
                    "fingerprint": item["fingerprint"],
                    "datetime": item["datetime"],
                    "label": item["label"],
                    "status": "in_progress",
                    **{sk: "not_started" for sk in build_shortcut.STATE_KEYS},
                }

            try:
                for k, sample_type, unit, sk, _, _ in build_shortcut.NUTRIENT_SPECS:
                    if ledger.get(sk) != "not_started":
                        continue
                    val = item["vals"][k]
                    if val > 0:
                        ledger[sk] = "pending"
                        self._save_ledger(item["id"], ledger)
                        self._write_health_sample(
                            {
                                "id": item["id"],
                                "type": sample_type,
                                "unit": unit,
                                "value": val,
                                "sample_date": item["datetime"],
                                "date_display": item["date_display"],
                            }
                        )
                        written_totals[k] += val
                        ledger[sk] = "done"
                    else:
                        ledger[sk] = "zero"

                if any(ledger[k] not in ("done", "zero") for k in build_shortcut.STATE_KEYS):
                    return {"status": "error", "code": "invalid_final_ledger"}
                ledger["status"] = "completed"
                self._save_ledger(item["id"], ledger)
            except InterruptedError:
                return {"status": "error", "code": "run_interrupted"}
            except OSError:
                return {"status": "error", "code": "save_file_failed"}

            results["success"] += 1
            cal_str = norm_num_str(item["vals"]["calories"])
            if len(brief_res_rows) < 3:
                brief_res_rows.append(f"[成功] {item['brief_name']} {cal_str}kcal")
            full_res_rows.append(f"[成功] {item['date_display']} | {item['label']} ({cal_str} kcal)")

        if len(normalized) > 3:
            brief_res_rows.append(f"…另有 {len(normalized) - 3} 条，可点「查看完整结果」")

        fin_hdr = (
            f"成功 {results['success']}｜跳过 {results['skipped']}｜"
            f"冲突 {results['conflict']}｜待核 {results['failed_or_check']}\n"
            f"实写 {norm_num_str(written_totals['calories'])} kcal｜"
            f"蛋{norm_num_str(written_totals['protein'])} 碳{norm_num_str(written_totals['carbs'])} 脂{norm_num_str(written_totals['fat'])} g"
        )
        if results["success"] == len(normalized) and preview_counts["recover"] == 0:
            final_compact = (
                f"已写入 {results['success']} 餐 · {norm_num_str(written_totals['calories'])} kcal"
            )
        else:
            final_compact = fin_hdr + "\n" + "\n".join(brief_res_rows)
        final_detail = fin_hdr + "\n\n" + "\n".join(full_res_rows)

        return {
            "status": "completed",
            "results": results,
            "debug_timing": debug_timing,
            "normalized": normalized,
            "confirm_prompt": confirm_prompt,
            "detail_sheet": detail_sheet,
            "viewed_detail": viewed_detail,
            "final_compact": final_compact,
            "final_detail": final_detail,
        }


class TestShortcutStaticStructure(unittest.TestCase):
    def setUp(self) -> None:
        self.plist = plistlib.loads(XML_PATH.read_bytes())
        self.actions = self.plist["WFWorkflowActions"]

    def test_metadata_and_signing_deliverable(self) -> None:
        self.assertEqual(self.plist["WFWorkflowName"], build_shortcut.SHORTCUT_DISPLAY_NAME)
        self.assertEqual(SIGNED_PATH.stem, build_shortcut.SHORTCUT_DISPLAY_NAME)
        self.assertIn("ActionExtension", self.plist["WFWorkflowTypes"])
        self.assertEqual(
            self.plist["WFWorkflowInputContentItemClasses"],
            ["WFStringContentItem", "WFURLContentItem"],
        )
        self.assertEqual(self.plist["WFWorkflowIcon"]["WFWorkflowIconGlyphNumber"], 62337)
        self.assertEqual(self.plist["WFWorkflowIcon"]["WFWorkflowIconStartColor"], 4292093695)
        self.assertTrue(SIGNED_PATH.exists())
        raw_signed = SIGNED_PATH.read_bytes()
        self.assertGreater(len(raw_signed), 20000)
        self.assertEqual(raw_signed[:4], b"AEA1")

        # Keep ledger folder path unversioned across shortcut upgrades
        ledger_paths = [
            a["WFWorkflowActionParameters"].get("WFFilePath")
            for a in self.actions
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.file.createfolder"
        ]
        self.assertEqual(ledger_paths, ["AI饮食记录/records"])
        save_paths = [
            a["WFWorkflowActionParameters"].get("WFFileDestinationPath")
            for a in self.actions
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.documentpicker.save"
        ]
        self.assertTrue(save_paths and all(p == "AI饮食记录/records/" for p in save_paths))

    def test_generated_xml_matches_generator(self) -> None:
        uuid_re = re.compile(r"[0-9A-F]{8}(?:-[0-9A-F]{4}){3}-[0-9A-F]{12}")

        def normalize_workflow_ids(plist: dict[str, Any]) -> dict[str, Any]:
            seen: dict[str, str] = {}

            def visit(value: Any) -> Any:
                if isinstance(value, str) and uuid_re.fullmatch(value):
                    return seen.setdefault(value, f"workflow-id-{len(seen)}")
                if isinstance(value, dict):
                    return {key: visit(value[key]) for key in sorted(value)}
                if isinstance(value, list):
                    return [visit(item) for item in value]
                return value

            return visit(plist)

        expected = normalize_workflow_ids(build_shortcut.build_shortcut_plist())
        committed = normalize_workflow_ids(self.plist)
        self.assertTrue(expected == committed, "Committed shortcut XML differs from the generator")

    def test_release_manifest_hashes_match_signed_deliverable(self) -> None:
        manifest = json.loads(RELEASE_MANIFEST_PATH.read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], build_shortcut.SHORTCUT_VERSION)
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertIn(manifest["status"], {"release_candidate", "release"})
        self.assertIn(manifest["ios_device_validation"], {"pending", "passed"})
        if manifest["status"] == "release":
            self.assertEqual(manifest["ios_device_validation"], "passed")
        self.assertNotIn("production_baseline", manifest)
        self.assertNotIn("artifact_commit", manifest)
        paths = [PROJECT_DIR / "source" / "build_shortcut.py", XML_PATH, SIGNED_PATH]
        expected = {
            path.relative_to(PROJECT_DIR).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in paths
        }
        self.assertEqual(manifest["artifacts"], expected)

    def test_plutil_and_playground_validator(self) -> None:
        pl = subprocess.run(["plutil", "-lint", str(XML_PATH)], capture_output=True, text=True)
        self.assertEqual(pl.returncode, 0, pl.stderr)

        if VALIDATOR_PATH is None:
            self.fail("Set SHORTCUTS_PLAYGROUND_VALIDATOR to the path of validate_shortcut.py")

        val = subprocess.run(
            [
                sys.executable,
                str(VALIDATOR_PATH),
                "--target-macos",
                "27",
                "--target-platform",
                "ios",
                str(XML_PATH),
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(val.stderr.strip(), "", val.stderr)
        if val.returncode == 0:
            self.assertEqual(val.stdout.strip(), "Validation passed.")
            return

        self.assertEqual(val.returncode, 1, val.stdout)
        lines = [line for line in val.stdout.splitlines() if line]
        self.assertGreaterEqual(len(lines), 4, val.stdout)
        self.assertEqual(lines[0], "Validation failed:")
        self.assertRegex(lines[1], r"^First failing action: index \d+ \(is\.workflow\.actions\.health\.quantity\.log\)$")
        self.assertTrue(lines[2].startswith("Snippet: "), val.stdout)
        for diagnostic in lines[3:]:
            self.assertRegex(
                diagnostic,
                r"^- Log Health Sample uses unknown WFQuantitySampleType '(?:Dietary Calories|Total Fat)' at index \d+$",
            )

    def test_all_numeric_conditionals_have_numeric_inputs(self) -> None:
        """Regression guard for the v1.1 Stage 5 `W Calories > 0` bug: EVERY numeric If must trace strictly to Number producers."""
        uuid_to_ident: dict[str, str] = {}
        var_assignments: dict[str, list[dict[str, Any]]] = {}
        for a in self.actions:
            ident = a["WFWorkflowActionIdentifier"]
            params = a.get("WFWorkflowActionParameters", {})
            uid = params.get("UUID")
            if isinstance(uid, str):
                uuid_to_ident[uid] = ident
            if ident == "is.workflow.actions.setvariable":
                vname = params.get("WFVariableName")
                vinp = params.get("WFInput")
                if isinstance(vname, str) and isinstance(vinp, dict):
                    var_assignments.setdefault(vname, []).append(vinp.get("Value", {}))

        def trace_leaf_idents(val_dict: dict[str, Any], seen_vars: set[str] | None = None) -> set[str]:
            seen = seen_vars or set()
            t = val_dict.get("Type")
            if t == "ActionOutput":
                uid = val_dict.get("OutputUUID", "")
                return {uuid_to_ident.get(uid, f"UNKNOWN:{uid}")}
            if t == "Variable":
                vname = val_dict.get("VariableName", "")
                if vname in seen:
                    return set()
                leaves: set[str] = set()
                assigns = var_assignments.get(vname, [])
                if not assigns:
                    return {f"UNASSIGNED_VAR:{vname}"}
                for a_val in assigns:
                    leaves.update(trace_leaf_idents(a_val, seen | {vname}))
                return leaves
            return {f"OTHER_TYPE:{t}"}

        checked_count = 0
        stage5_nutrient_gt0 = 0
        for idx, a in enumerate(self.actions):
            if a["WFWorkflowActionIdentifier"] != "is.workflow.actions.conditional":
                continue
            p = a.get("WFWorkflowActionParameters", {})
            checks: list[tuple[str, dict[str, Any]]] = []
            if p.get("WFCondition") in (0, 1, 2, 3, 1003):
                checks.append((f"idx={idx}", p))
            wc = p.get("WFConditions")
            if isinstance(wc, dict):
                for j, tmpl in enumerate(wc.get("Value", {}).get("WFActionParameterFilterTemplates", [])):
                    if tmpl.get("WFCondition") in (0, 1, 2, 3, 1003):
                        checks.append((f"idx={idx}[{j}]", tmpl))

            for loc, cp in checks:
                checked_count += 1
                nv = cp.get("WFNumberValue")
                self.assertIsInstance(nv, str, f"WFNumberValue missing/non-str at {loc}")
                self.assertRegex(nv, r"^-?\d+(\.\d+)?$", f"Invalid WFNumberValue at {loc}")
                inp = cp.get("WFInput")
                self.assertIsInstance(inp, dict, f"Missing WFInput at {loc}")
                self.assertEqual(inp.get("Type"), "Variable", f"WFInput not Variable wrapper at {loc}")
                var_att = inp.get("Variable", {})
                self.assertEqual(var_att.get("WFSerializationType"), "WFTextTokenAttachment")
                leaves = trace_leaf_idents(var_att.get("Value", {}))
                self.assertTrue(leaves, f"Empty producer trace at {loc}")
                for leaf in leaves:
                    self.assertIn(
                        leaf,
                        NUMERIC_PRODUCERS,
                        f"Numeric conditional at {loc} uses non-numeric producer {leaf!r}",
                    )
                # Verify Stage 5 > 0 nutrient checks specifically consume Math ActionOutputs
                if cp.get("WFCondition") == 2 and nv == "0" and var_att["Value"].get("OutputName") == "Calculation Result":
                    stage5_nutrient_gt0 += 1

        self.assertGreaterEqual(checked_count, 15)
        self.assertEqual(stage5_nutrient_gt0, 4, "Expected exactly 4 coerced Math > 0 checks for nutrients")

        # Also verify no time picker (`ask`) remains in v1.2
        ask_actions = [a for a in self.actions if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.ask"]
        self.assertEqual(ask_actions, [], "v1.2 should not prompt for time via Ask for Input")

    def test_zero_network_zero_health_reads_and_exact_health_writes(self) -> None:
        forbidden = {
            "is.workflow.actions.downloadurl",
            "is.workflow.actions.openurl",
            "is.workflow.actions.openxcallbackurl",
            "is.workflow.actions.filter.health.quantity",
            "is.workflow.actions.properties.health.quantity",
            "is.workflow.actions.health.workout.log",
            "is.workflow.actions.runshellscript",
            "is.workflow.actions.runjavascriptonwebpage",
        }
        health_logs = []
        save_count = 0
        for a in self.actions:
            ident = a["WFWorkflowActionIdentifier"]
            self.assertNotIn(ident, forbidden)
            if ident == "is.workflow.actions.health.quantity.log":
                health_logs.append(a["WFWorkflowActionParameters"])
            elif ident == "is.workflow.actions.documentpicker.save":
                save_count += 1

        self.assertEqual(save_count, 5)
        self.assertEqual(len(health_logs), 4)
        math_uuids = {
            a["WFWorkflowActionParameters"]["UUID"]
            for a in self.actions
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.math"
            and "UUID" in a["WFWorkflowActionParameters"]
        }
        got_types = []
        for p in health_logs:
            self.assertNotIn("WFQuantitySampleAdditionalQuantity", p)
            stype = p["WFQuantitySampleType"]
            unit = p["WFQuantitySampleQuantity"]["Value"]["Unit"]
            mag_var = p["WFQuantitySampleQuantity"]["Value"]["Magnitude"]
            self.assertIsInstance(mag_var, dict)
            self.assertEqual(mag_var.get("Type"), "ActionOutput")
            self.assertEqual(mag_var.get("OutputName"), "Calculation Result")
            self.assertIn(mag_var.get("OutputUUID"), math_uuids)
            got_types.append((stype, unit))
            sdate = p.get("WFQuantitySampleDate")
            self.assertIsNotNone(sdate)
            self.assertEqual(sdate.get("WFSerializationType"), "WFTextTokenString")
            val = sdate.get("Value", {})
            self.assertEqual(val.get("string"), "\ufffc")
            self.assertEqual(
                val.get("attachmentsByRange"),
                {"{0, 1}": {"Type": "Variable", "VariableName": "Record Date"}},
            )

        self.assertEqual(
            got_types,
            [
                ("Dietary Calories", "kcal"),
                ("Protein", "g"),
                ("Carbohydrates", "g"),
                ("Total Fat", "g"),
            ],
        )

    def test_utf16_offsets_and_no_external_urls_or_user_paths_in_plist(self) -> None:
        offset_errors = verify_utf16_token_strings(self.plist)
        self.assertEqual(offset_errors, [], "\n".join(offset_errors))
        raw_str = XML_PATH.read_text(encoding="utf-8")
        urls = re.findall(r"https?://[^\s<\"']+", raw_str)
        self.assertEqual(urls, ["http://www.apple.com/DTDs/PropertyList-1.0.dtd"])
        self.assertIsNone(re.search(r"/[U]sers/(?!<username>)", raw_str))

    def test_format_date_uses_real_ios_custom_format_key(self) -> None:
        """Regression guard for YYYY-MM-DD real-device failure: pattern must be in WFDateFormat, not WFDateFormatString."""
        fmt_actions = [
            a["WFWorkflowActionParameters"]
            for a in self.actions
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.format.date"
        ]
        self.assertGreaterEqual(len(fmt_actions), 6)
        patterns: set[str] = set()
        for p in fmt_actions:
            self.assertEqual(p.get("WFDateFormatStyle"), "Custom")
            pat = p.get("WFDateFormat")
            self.assertIsInstance(pat, str)
            self.assertTrue(pat and pat != "Custom", f"Invalid custom WFDateFormat pattern: {pat!r}")
            self.assertNotIn("WFDateFormatString", p)
            patterns.add(pat)

        self.assertEqual(
            patterns,
            {"HH:mm:ss", "yyyy-MM-dd", "yyyy-MM-dd'T'HH:mm:ssXXXXX", "yyyy-MM-dd HH:mm:ss", "XXXXX"},
        )

    def test_confirmation_and_final_report_overflow_protection(self) -> None:
        """Main confirm menus & final alerts stay compact (<=3 capped brief rows); full details live in Show Result."""
        menus = [
            a["WFWorkflowActionParameters"]
            for a in self.actions
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.choosefrommenu"
            and a["WFWorkflowActionParameters"].get("WFControlFlowMode") == 0
        ]
        alerts = [
            a["WFWorkflowActionParameters"]
            for a in self.actions
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.alert"
        ]
        show_results = [
            a["WFWorkflowActionParameters"]
            for a in self.actions
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.showresult"
        ]

        # Collect VariableNames referenced by each token string parameter
        def referenced_vars(tok_dict: Any) -> set[str]:
            if not isinstance(tok_dict, dict):
                return set()
            atts = tok_dict.get("Value", {}).get("attachmentsByRange", {})
            return {
                v.get("VariableName")
                for v in atts.values()
                if isinstance(v, dict) and v.get("Type") == "Variable"
            }

        # No menu prompt or alert may embed unbounded Detail Lines or Full Result Lines
        for mp in menus:
            prompt_vars = referenced_vars(mp.get("WFMenuPrompt"))
            self.assertNotIn("Detail Lines", prompt_vars)
            self.assertNotIn("Full Result Lines", prompt_vars)
        for ap in alerts:
            msg_vars = referenced_vars(ap.get("WFAlertActionMessage"))
            self.assertNotIn("Detail Lines", msg_vars)
            self.assertNotIn("Full Result Lines", msg_vars)

        # Explicit dry runs have their own menus and neither path leaks options into the other.
        write_menus = [m["WFMenuItems"] for m in menus if "确认写入 Apple 健康" in m.get("WFMenuItems", [])]
        self.assertCountEqual(
            write_menus,
            [["确认写入 Apple 健康", "查看明细", "取消"], ["确认写入 Apple 健康", "取消"]],
        )
        preview_menus = [m["WFMenuItems"] for m in menus if "完成预览" in m.get("WFMenuItems", [])]
        self.assertCountEqual(
            preview_menus,
            [["查看明细", "完成预览", "取消"], ["完成预览", "取消"]],
        )
        self.assertTrue(any("查看完整结果" in m.get("WFMenuItems", []) for m in menus))

        # Result actions use the separate detail value, not the alert/menu summary.
        sr_vars = set()
        for sr in show_results:
            sr_vars |= referenced_vars(sr.get("Text"))
        self.assertIn("Report Details", sr_vars)
        self.assertNotIn("Report Summary", sr_vars)

        # Brief Added Count < 3 and Brief Result Count < 3 cap conditionals exist
        cap_vars = []
        for a in self.actions:
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.conditional":
                p = a["WFWorkflowActionParameters"]
                if p.get("WFCondition") == 0 and p.get("WFNumberValue") == "3":
                    v = p.get("WFInput", {}).get("Variable", {}).get("Value", {}).get("VariableName")
                    if v:
                        cap_vars.append(v)
        self.assertIn("Brief Added Count", cap_vars)
        self.assertIn("Brief Result Count", cap_vars)

    def test_recovery_menu_labels_and_branches(self) -> None:
        """Check that the recovery choices stay concise and match the menu branches."""
        expected_recovery_items = [
            "稍后处理",
            "待确认项已写，只补其余",
            "待确认项未写，一起补写",
        ]
        rec_menus = [
            a["WFWorkflowActionParameters"]
            for a in self.actions
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.choosefrommenu"
            and a["WFWorkflowActionParameters"].get("WFControlFlowMode") == 0
            and expected_recovery_items[0] in a["WFWorkflowActionParameters"].get("WFMenuItems", [])
        ]
        self.assertEqual(len(rec_menus), 1)
        rec_menu = rec_menus[0]
        self.assertEqual(rec_menu["WFMenuItems"], expected_recovery_items)
        for item in rec_menu["WFMenuItems"]:
            self.assertLessEqual(len(item), 15, f"Recovery menu option too long for iOS UI: {item!r}")

        gid = rec_menu["GroupingIdentifier"]
        rec_cases = [
            a["WFWorkflowActionParameters"].get("WFMenuItemTitle")
            for a in self.actions
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.choosefrommenu"
            and a["WFWorkflowActionParameters"].get("GroupingIdentifier") == gid
            and a["WFWorkflowActionParameters"].get("WFControlFlowMode") == 1
        ]
        self.assertEqual(rec_cases, expected_recovery_items)

    def test_workflowkit_health_sample_deserialization(self) -> None:
        """Use the macOS native reader when available, including dyld-cached frameworks."""
        if sys.platform != "darwin":
            self.skipTest("Native WorkflowKit deserialization requires macOS")

        import ctypes
        import ctypes.util

        try:
            objc = ctypes.cdll.LoadLibrary(ctypes.util.find_library("objc"))
            ctypes.cdll.LoadLibrary("/System/Library/Frameworks/Foundation.framework/Foundation")
            ctypes.cdll.LoadLibrary("/System/Library/PrivateFrameworks/WorkflowKit.framework/WorkflowKit")
        except OSError as exc:
            self.skipTest(f"Unable to load WorkflowKit: {exc}")

        objc.objc_getClass.restype = ctypes.c_void_p
        objc.objc_getClass.argtypes = [ctypes.c_char_p]
        objc.sel_registerName.restype = ctypes.c_void_p
        objc.sel_registerName.argtypes = [ctypes.c_char_p]

        def msg(obj: Any, sel: str, *args: Any, restype: Any = ctypes.c_void_p, argtypes: list[Any] | None = None) -> Any:
            fn = ctypes.CFUNCTYPE(restype, ctypes.c_void_p, ctypes.c_void_p, *(argtypes or []))(
                ctypes.cast(objc.objc_msgSend, ctypes.c_void_p).value
            )
            return fn(obj, objc.sel_registerName(sel.encode()), *args)

        NSData = objc.objc_getClass(b"NSData")
        NSPLS = objc.objc_getClass(b"NSPropertyListSerialization")
        WFQPS = objc.objc_getClass(b"WFQuantityParameterState")
        WFDSS = objc.objc_getClass(b"WFDateSubstitutableState")
        WFDFP = objc.objc_getClass(b"WFDateFieldParameter")
        WFDFPS = objc.objc_getClass(b"WFDateFieldParameterState")

        def to_ns(py_obj: Any) -> Any:
            raw = plistlib.dumps(py_obj, fmt=plistlib.FMT_BINARY)
            ns_data = msg(NSData, "dataWithBytes:length:", raw, len(raw), argtypes=[ctypes.c_char_p, ctypes.c_ulong])
            return msg(
                NSPLS,
                "propertyListWithData:options:format:error:",
                ns_data,
                0,
                None,
                None,
                argtypes=[ctypes.c_void_p, ctypes.c_ulong, ctypes.c_void_p, ctypes.c_void_p],
            )

        def desc(ns_obj: Any) -> str:
            if not ns_obj:
                return "nil"
            s = msg(ns_obj, "description")
            c = msg(s, "UTF8String", restype=ctypes.c_char_p)
            return c.decode("utf-8", errors="replace") if c else "nil"

        date_param = msg(
            msg(WFDFP, "alloc"),
            "initWithDefinition:",
            to_ns({"Key": "WFQuantitySampleDate"}),
            argtypes=[ctypes.c_void_p],
        )
        self.assertTrue(date_param)
        bad_attachment = msg(
            msg(WFDFPS, "alloc"),
            "initWithSerializedRepresentation:variableProvider:parameter:",
            to_ns({"Value": {"Type": "Variable", "VariableName": "Record Date"}, "WFSerializationType": "WFTextTokenAttachment"}),
            None,
            date_param,
            argtypes=[ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p],
        )
        self.assertFalse(bad_attachment, "WFTextTokenAttachment must remain invalid on WFDateFieldParameterState (v1.2.2 regression)")

        health_logs = [
            a["WFWorkflowActionParameters"]
            for a in self.actions
            if a["WFWorkflowActionIdentifier"] == "is.workflow.actions.health.quantity.log"
        ]
        self.assertEqual(len(health_logs), 4)
        for p in health_logs:
            q_state = msg(
                msg(WFQPS, "alloc"),
                "initWithSerializedRepresentation:variableProvider:parameter:",
                to_ns(p["WFQuantitySampleQuantity"]),
                None,
                None,
                argtypes=[ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p],
            )
            self.assertTrue(q_state)
            mag_state = msg(q_state, "magnitudeState")
            mag_var_desc = desc(msg(mag_state, "variable"))
            self.assertIn("WFActionOutputVariable", mag_var_desc)
            self.assertIn("Calculation Result", mag_var_desc)
            self.assertNotIn("未知变量", mag_var_desc)
            self.assertNotEqual(mag_var_desc, "nil")

            d_state = msg(
                msg(WFDSS, "alloc"),
                "initWithSerializedRepresentation:variableProvider:parameter:",
                to_ns(p["WFQuantitySampleDate"]),
                None,
                date_param,
                argtypes=[ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p],
            )
            self.assertTrue(d_state)
            d_vars_desc = desc(msg(d_state, "containedVariables"))
            self.assertIn("WFUserDefinedVariable", d_vars_desc)
            self.assertIn("Record Date", d_vars_desc)

            df_state = msg(
                msg(WFDFPS, "alloc"),
                "initWithSerializedRepresentation:variableProvider:parameter:",
                to_ns(p["WFQuantitySampleDate"]),
                None,
                date_param,
                argtypes=[ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p],
            )
            self.assertTrue(df_state, "WFQuantitySampleDate failed WFDateFieldParameterState deserialization")
            df_vars_desc = desc(msg(df_state, "containedVariables"))
            self.assertIn("WFUserDefinedVariable", df_vars_desc)
            self.assertIn("Record Date", df_vars_desc)


class TestScenariosAndV12Features(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = tempfile.TemporaryDirectory()
        self.ledger_dir = Path(self.tmpdir.name) / "records"

    def tearDown(self) -> None:
        self.tmpdir.cleanup()

    def _load(self, name: str) -> str:
        return (FIXTURES_DIR / name).read_text(encoding="utf-8")

    def _without_dry_run(self, name: str) -> str:
        d = json.loads(self._load(name))
        d.pop("dry_run", None)
        return json.dumps(d, ensure_ascii=False)

    def _seed_ledger(self, directory: Path, entry: dict[str, Any]) -> Path:
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{entry['id']}.json"
        path.write_text(json.dumps(entry, ensure_ascii=False), encoding="utf-8")
        return path

    def test_01_minimal_6_field_single_meal_and_5_save_wal(self) -> None:
        sim_dry = ReferenceSimulatorV12(self.ledger_dir)
        res_dry = sim_dry.run(self._load("01_single_meal.json"))
        self.assertEqual(res_dry["status"], "dry_run_preview")
        self.assertTrue(res_dry["debug_timing"])
        self.assertEqual(sim_dry.health_writes, [])
        self.assertEqual(sim_dry.ledger_saves, 0)

        sim_ok = ReferenceSimulatorV12(self.ledger_dir)
        res_ok = sim_ok.run(self._without_dry_run("01_single_meal.json"))
        self.assertEqual(res_ok["status"], "completed")
        self.assertEqual(res_ok["results"]["success"], 1)
        self.assertEqual(len(sim_ok.health_writes), 4)
        self.assertEqual(sim_ok.ledger_saves, 5)
        self.assertEqual(res_ok["normalized"][0]["label"], "20261201-lunch-01")
        self.assertEqual(res_ok["normalized"][0]["datetime"], "2026-12-01T21:30:00+08:00")

    def test_02_zero_macro_valid_skips_zero_nutrients(self) -> None:
        sim = ReferenceSimulatorV12(self.ledger_dir)
        res = sim.run(self._without_dry_run("14_zero_macro_valid.json"))
        self.assertEqual(res["status"], "completed")
        self.assertEqual([w["type"] for w in sim.health_writes], ["Dietary Calories", "Protein"])
        # calories pending, protein pending, final completed -> 3 saves
        self.assertEqual(sim.ledger_saves, 3)
        ledger = json.loads((self.ledger_dir / "20261201-drink-03.json").read_text(encoding="utf-8"))
        self.assertEqual(ledger["carbs_state"], "zero")
        self.assertEqual(ledger["fat_state"], "zero")
        self.assertEqual(ledger["status"], "completed")

    def test_03_optional_meal_food_combinations(self) -> None:
        for idx, rec_extra in enumerate(
            [
                {},  # both missing
                {"meal": "早餐"},  # food missing
                {"food": "水煮蛋两只（合成样例）"},  # meal missing
            ],
            start=1,
        ):
            payload = {
                "version": 1,
                "records": [
                    {
                        "id": f"20261201-test-0{idx}",
                        "datetime": "2026-12-01",
                        "calories": 150,
                        "protein": 13,
                        "carbs": 1,
                        "fat": 10,
                        **rec_extra,
                    }
                ],
            }
            sim = ReferenceSimulatorV12(self.ledger_dir)
            res = sim.run(json.dumps(payload, ensure_ascii=False))
            self.assertEqual(res["status"], "completed")
            self.assertEqual(res["results"]["success"], 1)

    def test_04_legacy_v11_ledger_compatibility_and_float_equivalence(self) -> None:
        self.ledger_dir.mkdir(parents=True, exist_ok=True)
        legacy = json.loads(self._load("12_legacy_v11_completed_ledger.json"))
        (self.ledger_dir / "20261201-lunch-01.json").write_text(json.dumps(legacy), encoding="utf-8")

        # Incoming JSON omits meal/food and uses equivalent integer macros (650 vs 650.0 in legacy)
        sim_same = ReferenceSimulatorV12(self.ledger_dir)
        res_same = sim_same.run(self._without_dry_run("01_single_meal.json"))
        self.assertEqual(res_same["status"], "fast_exit")
        self.assertEqual(res_same["preview_counts"]["skip"], 1)
        self.assertEqual(res_same["preview_counts"]["conflict"], 0)
        self.assertEqual(sim_same.health_writes, [])

        # Equivalent payload with renamed meal/food & float values (650.0) also skips cleanly
        renamed = json.loads(self._without_dry_run("01_single_meal.json"))
        renamed["records"][0].update({"meal": "午饭", "food": "换个展示名", "calories": 650.0, "protein": 35.0})
        sim_ren = ReferenceSimulatorV12(self.ledger_dir)
        res_ren = sim_ren.run(json.dumps(renamed, ensure_ascii=False))
        self.assertEqual(res_ren["status"], "fast_exit")
        self.assertEqual(res_ren["preview_counts"]["skip"], 1)

        # Actual macro change under same ID -> conflict block
        sim_conf = ReferenceSimulatorV12(self.ledger_dir)
        res_conf = sim_conf.run(self._without_dry_run("04_conflict_same_id.json"))
        self.assertEqual(res_conf["status"], "fast_exit")
        self.assertEqual(res_conf["preview_counts"]["conflict"], 1)

    def test_05_date_only_same_day_and_historical_backfill_and_invalid_calendar(self) -> None:
        run_ts = datetime(2026, 12, 2, 21, 30, 0, tzinfo=ZoneInfo("Asia/Shanghai"))
        payload = {
            "version": 1,
            "records": [
                {
                    "id": "20261202-dinner-01",
                    "datetime": "2026-12-02",
                    "calories": 600,
                    "protein": 30,
                    "carbs": 70,
                    "fat": 20,
                },
                {
                    "id": "20261201-dinner-01",
                    "datetime": "2026-12-01",
                    "calories": 550,
                    "protein": 28,
                    "carbs": 68,
                    "fat": 18,
                },
                {
                    "id": "20261130-lunch-01",
                    "datetime": "2026-11-30T12:15:00+08:00",
                    "calories": 500,
                    "protein": 25,
                    "carbs": 60,
                    "fat": 16,
                },
            ],
        }
        sim = ReferenceSimulatorV12(self.ledger_dir, run_now=run_ts)
        res = sim.run(json.dumps(payload, ensure_ascii=False))
        self.assertEqual(res["status"], "completed")
        self.assertEqual(res["results"]["success"], 3)
        self.assertEqual(res["normalized"][0]["datetime"], "2026-12-02T21:30:00+08:00")
        self.assertEqual(res["normalized"][1]["datetime"], "2026-12-01T21:30:00+08:00")
        self.assertEqual(res["normalized"][2]["datetime"], "2026-11-30T12:15:00+08:00")

        # Invalid calendar date 2026-02-29 must fail cleanly (calendar round-trip guard)
        bad_cal = {
            "version": 1,
            "records": [
                {
                    "id": "20260229-lunch-01",
                    "datetime": "2026-02-29",
                    "calories": 400,
                    "protein": 20,
                    "carbs": 50,
                    "fat": 12,
                }
            ],
        }
        sim_bad = ReferenceSimulatorV12(self.ledger_dir, run_now=run_ts)
        res_bad = sim_bad.run(json.dumps(bad_cal, ensure_ascii=False))
        self.assertEqual(res_bad["status"], "error")
        self.assertEqual(res_bad["code"], "invalid_calendar_date")

        # Regex-invalid date such as 2026-02-30 must also fail cleanly
        bad_re = {
            "version": 1,
            "records": [
                {
                    "id": "20260230-lunch-01",
                    "datetime": "2026-02-30",
                    "calories": 400,
                    "protein": 20,
                    "carbs": 50,
                    "fat": 12,
                }
            ],
        }
        sim_re = ReferenceSimulatorV12(self.ledger_dir, run_now=run_ts)
        res_re = sim_re.run(json.dumps(bad_re, ensure_ascii=False))
        self.assertEqual(res_re["status"], "error")
        self.assertEqual(res_re["code"], "invalid_datetime")

        # Control pair on exact same date: 2026-12-01 (date-only) vs 2026-12-01T12:00:00+08:00 (full ISO)
        p_date = {
            "version": 1,
            "dry_run": True,
            "debug_timing": True,
            "records": [
                {
                    "id": "20261201-ctl-01",
                    "datetime": "2026-12-01",
                    "calories": 650,
                    "protein": 35,
                    "carbs": 80,
                    "fat": 20,
                }
            ],
        }
        res_date_ok = ReferenceSimulatorV12(self.ledger_dir, run_now=run_ts).run(
            json.dumps(p_date, ensure_ascii=False)
        )
        self.assertEqual(res_date_ok["status"], "dry_run_preview")
        self.assertEqual(res_date_ok["normalized"][0]["datetime"], "2026-12-01T21:30:00+08:00")

        p_full = {
            "version": 1,
            "dry_run": True,
            "debug_timing": True,
            "records": [
                {
                    "id": "20261201-ctl-02",
                    "datetime": "2026-12-01T12:00:00+08:00",
                    "calories": 650,
                    "protein": 35,
                    "carbs": 80,
                    "fat": 20,
                }
            ],
        }
        res_full_ok = ReferenceSimulatorV12(self.ledger_dir, run_now=run_ts).run(
            json.dumps(p_full, ensure_ascii=False)
        )
        self.assertEqual(res_full_ok["status"], "dry_run_preview")
        self.assertEqual(res_full_ok["normalized"][0]["datetime"], "2026-12-01T12:00:00+08:00")

    def test_06_cross_midnight_and_dst_target_timezone_offset(self) -> None:
        # Cross-midnight: running at 2026-12-02 00:05 to backfill 2026-12-01 keeps date 2026-12-01!
        midnight_run = datetime(2026, 12, 2, 0, 5, 0, tzinfo=ZoneInfo("Asia/Shanghai"))
        p_mid = {
            "version": 1,
            "records": [
                {
                    "id": "20261201-supper-09",
                    "datetime": "2026-12-01",
                    "calories": 300,
                    "protein": 20,
                    "carbs": 30,
                    "fat": 10,
                }
            ],
        }
        sim_mid = ReferenceSimulatorV12(self.ledger_dir, run_now=midnight_run)
        res_mid = sim_mid.run(json.dumps(p_mid, ensure_ascii=False))
        self.assertEqual(res_mid["normalized"][0]["datetime"], "2026-12-01T00:05:00+08:00")

        # DST: running during Europe/Oslo winter (+01:00) for a summer date (2026-07-15) must use +02:00!
        oslo_winter = datetime(2026, 12, 1, 21, 30, 0, tzinfo=ZoneInfo("Europe/Oslo"))
        p_dst = {
            "version": 1,
            "records": [
                {
                    "id": "20260715-lunch-01",
                    "datetime": "2026-07-15",
                    "calories": 480,
                    "protein": 30,
                    "carbs": 50,
                    "fat": 15,
                }
            ],
        }
        sim_dst = ReferenceSimulatorV12(
            self.ledger_dir, run_now=oslo_winter, tz_name="Europe/Oslo"
        )
        res_dst = sim_dst.run(json.dumps(p_dst, ensure_ascii=False))
        self.assertEqual(res_dst["normalized"][0]["datetime"], "2026-07-15T21:30:00+02:00")

        # Re-importing the exact same instant using UTC 'Z' notation matches canonical v2 epoch fingerprint -> skip!
        p_utc_equiv = {
            "version": 1,
            "records": [
                {
                    "id": "20260715-lunch-01",
                    "datetime": "2026-07-15T19:30:00Z",
                    "calories": 480,
                    "protein": 30,
                    "carbs": 50,
                    "fat": 15,
                }
            ],
        }
        sim_eq = ReferenceSimulatorV12(self.ledger_dir, run_now=oslo_winter, tz_name="Europe/Oslo")
        res_eq = sim_eq.run(json.dumps(p_utc_equiv, ensure_ascii=False))
        self.assertEqual(res_eq["status"], "fast_exit")
        self.assertEqual(res_eq["preview_counts"]["skip"], 1)

    def test_07_reimport_same_date_only_at_different_run_times(self) -> None:
        t1 = datetime(2026, 12, 1, 12, 15, 0, tzinfo=ZoneInfo("Asia/Shanghai"))
        t2 = datetime(2026, 12, 1, 21, 45, 30, tzinfo=ZoneInfo("Asia/Shanghai"))
        t3 = datetime(2026, 12, 2, 8, 0, 0, tzinfo=ZoneInfo("Asia/Shanghai"))
        raw = self._without_dry_run("01_single_meal.json")

        sim1 = ReferenceSimulatorV12(self.ledger_dir, run_now=t1)
        res1 = sim1.run(raw)
        self.assertEqual(res1["results"]["success"], 1)

        # Later same day AND next day: both reuse stored 12:15:00+08:00 timestamp and fast-exit skip!
        for t in (t2, t3):
            sim_re = ReferenceSimulatorV12(self.ledger_dir, run_now=t)
            res_re = sim_re.run(raw)
            self.assertEqual(res_re["status"], "fast_exit")
            self.assertEqual(res_re["preview_counts"]["skip"], 1)
            self.assertEqual(res_re["preview_counts"]["conflict"], 0)
            self.assertEqual(sim_re.health_writes, [])

    def test_08_boolean_and_numeric_flags_across_locales(self) -> None:
        base = json.loads(self._without_dry_run("01_single_meal.json"))
        for locale in ("zh", "en", "nb"):
            for d_val, t_val, exp_dry, exp_tm in [
                (True, True, True, True),
                (False, False, False, False),
                (1, 1, True, True),
                (0, 0, False, False),
                (True, 0, True, False),
                (0, True, False, True),
            ]:
                p = dict(base)
                p["dry_run"] = d_val
                p["debug_timing"] = t_val
                sub_dir = Path(self.tmpdir.name) / f"flags_{locale}_{d_val}_{t_val}"
                sim = ReferenceSimulatorV12(sub_dir, locale_bool_style=locale)
                res = sim.run(json.dumps(p, ensure_ascii=False))
                self.assertEqual(bool(res["debug_timing"]), exp_tm)
                if exp_dry:
                    self.assertEqual(res["status"], "dry_run_preview")
                    self.assertEqual(sim.health_writes, [], "dry_run must NEVER write to HealthKit")
                else:
                    self.assertEqual(res["status"], "completed")
                    self.assertEqual(len(sim.health_writes), 4)

    def test_09_batch_missing_abnormal_duplicate_cancel_recovery_and_race(self) -> None:
        # Batch 3 meals -> 10 Health writes (drink has carbs=0, fat=0 -> skips 2)
        sim_b = ReferenceSimulatorV12(self.ledger_dir)
        res_b = sim_b.run(self._without_dry_run("02_batch_meals.json"))
        self.assertEqual(res_b["results"]["success"], 3)
        self.assertEqual(len(sim_b.health_writes), 10)

        # Missing protein -> explicit error, never zero
        self.assertEqual(
            ReferenceSimulatorV12(self.ledger_dir).run(self._load("06_missing_fields.json")),
            {"status": "error", "code": "missing_field:protein"},
        )
        # Invalid JSON & abnormal values
        self.assertEqual(
            ReferenceSimulatorV12(self.ledger_dir).run(self._load("05_invalid_json.txt"))["status"],
            "error",
        )
        self.assertEqual(
            ReferenceSimulatorV12(self.ledger_dir).run(self._load("07_abnormal_values.json"))["status"],
            "error",
        )
        # Cancel writes nothing
        sim_c = ReferenceSimulatorV12(Path(self.tmpdir.name) / "cancel_records")
        res_c = sim_c.run(self._without_dry_run("10_user_cancel_dry_run.json"), menu_choice="cancel")
        self.assertEqual(res_c["status"], "cancelled")
        self.assertEqual(sim_c.health_writes, [])

        # v1.1 `W Calories > 0` failure left 0 ledger -> clean retry on v1.2 writes once
        self.ledger_dir.mkdir(parents=True, exist_ok=True)
        # Interrupted recovery on both v2 and legacy v1.1 interrupted ledgers
        for idx, ledger_name in enumerate(("11_interrupted_ledger.json", "13_legacy_v11_interrupted_ledger.json"), start=1):
            rdir = Path(self.tmpdir.name) / f"recover_{idx}"
            rdir.mkdir(parents=True, exist_ok=True)
            (rdir / "20261201-lunch-recover.json").write_text(
                self._load(ledger_name), encoding="utf-8"
            )
            raw_rec = self._without_dry_run("11_partial_failure_recovery.json")
            sim_ab = ReferenceSimulatorV12(rdir)
            self.assertEqual(
                sim_ab.run(raw_rec, recover_choice="abort")["results"]["failed_or_check"],
                1,
            )
            sim_ok = ReferenceSimulatorV12(rdir)
            res_ok = sim_ok.run(raw_rec, recover_choice="resume_not_started_only")
            self.assertEqual(res_ok["results"]["success"], 1)
            self.assertEqual([w["type"] for w in sim_ok.health_writes], ["Carbohydrates", "Total Fat"])
            upgraded = json.loads((rdir / "20261201-lunch-recover.json").read_text(encoding="utf-8"))
            self.assertTrue(upgraded["fingerprint"].startswith("v2|"))
            self.assertEqual(upgraded["status"], "completed")

        # URL round-trip check
        raw_obj = json.loads(self._load("09_chinese_url_encoding.json"))
        raw_obj["records"][0]["food"] += "（含字面 %2B）"
        compact = json.dumps(raw_obj, ensure_ascii=False, separators=(",", ":"))
        url = f"shortcuts://run-shortcut?name={quote('AI饮食记录', safe='')}&input=text&text={quote(compact, safe='')}"
        self.assertNotIn("+", url.split("text=")[1])
        self.assertEqual(json.loads(parse_qs(urlparse(url).query)["text"][0]), raw_obj)

        # Save failure before first HealthKit write aborts safely
        fail_dir = Path(self.tmpdir.name) / "fail_save"
        sim_fs = ReferenceSimulatorV12(fail_dir, fail_save_on_call=1)
        self.assertEqual(
            sim_fs.run(self._without_dry_run("01_single_meal.json")),
            {"status": "error", "code": "save_file_failed"},
        )
        self.assertEqual(sim_fs.health_writes, [])

    def test_10_concurrency_race_recheck_with_v2_and_legacy_ledgers(self) -> None:
        raw_payload = self._without_dry_run("01_single_meal.json")
        fixed_now = datetime(2026, 12, 1, 21, 30, 0, tzinfo=ZoneInfo("Asia/Shanghai"))

        def concurrent_writer() -> None:
            ReferenceSimulatorV12(self.ledger_dir, run_now=fixed_now).run(raw_payload)

        sim = ReferenceSimulatorV12(self.ledger_dir, run_now=fixed_now)
        res = sim.run(raw_payload, on_before_stage5=concurrent_writer)
        self.assertEqual(res["results"]["skipped"], 1)
        self.assertEqual(res["results"]["success"], 0)
        self.assertEqual(sim.health_writes, [])

        # Concurrent in_progress instance (including legacy fingerprint) triggers race_block
        race_dir = Path(self.tmpdir.name) / "race_records"
        in_prog = {
            "id": "20261201-lunch-01",
            "fingerprint": "2026-12-01T21:30:00+08:00|午餐|旧名称|650|35|80|20",
            "datetime": "2026-12-01T21:30:00+08:00",
            "status": "in_progress",
            "calories_state": "pending",
            "protein_state": "not_started",
            "carbs_state": "not_started",
            "fat_state": "not_started",
        }

        def concurrent_in_progress() -> None:
            race_dir.mkdir(parents=True, exist_ok=True)
            (race_dir / "20261201-lunch-01.json").write_text(
                json.dumps(in_prog, ensure_ascii=False), encoding="utf-8"
            )

        sim2 = ReferenceSimulatorV12(race_dir, run_now=fixed_now)
        res2 = sim2.run(raw_payload, on_before_stage5=concurrent_in_progress)
        self.assertEqual(res2["results"]["failed_or_check"], 1)
        self.assertEqual(sim2.health_writes, [])

    def test_11_compact_summary_length_cap_and_detail_view(self) -> None:
        # 1. Keep confirmation compact for a three-meal batch.
        res3 = ReferenceSimulatorV12(self.ledger_dir).run(
            self._without_dry_run("02_batch_meals.json"), view_detail_first=True
        )
        p3 = res3["confirm_prompt"]
        self.assertLessEqual(len(p3.splitlines()), 5)
        self.assertLessEqual(len(p3), 200)
        self.assertIn("2026-12-01", p3)
        self.assertIn("预计新增", p3)
        self.assertIn("1115 kcal", p3)
        self.assertNotIn("跳过0", p3)
        self.assertNotIn("20261201-breakfast-01", p3)
        self.assertNotIn("T19:15:00+08:00", p3)
        self.assertTrue(res3["viewed_detail"])
        self.assertIn("20261201-breakfast-01", res3["detail_sheet"])
        self.assertIn("2026-12-01T19:15:00+08:00", res3["detail_sheet"])

        # 2. Large 15-meal batch with 40-char food names & omitted meal/food still hard-capped at <=6 lines
        big_records = []
        for i in range(1, 16):
            rec: dict[str, Any] = {
                "id": f"20261201-meal-{i:02d}",
                "datetime": "2026-12-01",
                "calories": 200,
                "protein": 10,
                "carbs": 25,
                "fat": 6,
                "food": f"超长食物名称用于测试溢出保护第{i:02d}号餐食带很多配料描述",
            }
            if i % 2 == 1:
                rec["meal"] = f"超长自定义餐别名称编号{i:02d}"
            big_records.append(rec)
        big_payload = json.dumps({"version": 1, "records": big_records}, ensure_ascii=False)

        # Cancel after viewing detail writes ZERO HealthKit samples & ZERO ledger files
        cancel_dir = Path(self.tmpdir.name) / "big_cancel"
        sim_cancel = ReferenceSimulatorV12(cancel_dir)
        res_cancel = sim_cancel.run(big_payload, view_detail_first=True, menu_choice="cancel")
        self.assertEqual(res_cancel["status"], "cancelled")
        self.assertEqual(sim_cancel.health_writes, [])
        self.assertFalse(cancel_dir.exists())
        self.assertLessEqual(len(res_cancel["confirm_prompt"].splitlines()), 6)
        self.assertLessEqual(len(res_cancel["confirm_prompt"]), 220)
        self.assertNotIn("20261201-meal-15", res_cancel["confirm_prompt"])
        self.assertIn("20261201-meal-15", res_cancel["detail_sheet"])

        # Confirm after viewing detail writes all 15 cleanly and keeps final report compact (<=6 lines)
        big_dir = Path(self.tmpdir.name) / "big_confirm"
        sim_ok = ReferenceSimulatorV12(big_dir)
        res_ok = sim_ok.run(big_payload, view_detail_first=True, menu_choice="confirm")
        self.assertEqual(res_ok["status"], "completed")
        self.assertEqual(res_ok["results"]["success"], 15)
        self.assertEqual(len(sim_ok.health_writes), 60)
        self.assertLessEqual(len(res_ok["final_compact"].splitlines()), 6)
        self.assertLessEqual(len(res_ok["final_compact"]), 220)
        self.assertTrue(res_ok["final_compact"].startswith("已写入"))
        self.assertIn("超长食物名称用于测试溢出保护第15号", res_ok["final_detail"])

    def test_12_corrupt_ledger_cannot_be_completed_or_recovered(self) -> None:
        entry = json.loads(self._load("12_legacy_v11_completed_ledger.json"))
        raw = self._without_dry_run("01_single_meal.json")
        cases = {
            "missing_id": ("id", None),
            "wrong_id": ("id", "synthetic-other-id"),
            "missing_datetime": ("datetime", None),
            "empty_datetime": ("datetime", ""),
            "missing_fingerprint": ("fingerprint", None),
            "invalid_fingerprint": ("fingerprint", "invalid"),
            "missing_status": ("status", None),
            "invalid_status": ("status", "unknown"),
            "missing_nutrient_state": ("calories_state", None),
            "unknown_nutrient_state": ("calories_state", "unknown"),
            "completed_with_pending": ("protein_state", "pending"),
            "completed_with_not_started": ("fat_state", "not_started"),
        }
        for case, (field, value) in cases.items():
            with self.subTest(case=case):
                ledger_dir = self.ledger_dir / case
                path = self._seed_ledger(ledger_dir, entry)
                malformed = dict(entry)
                if value is None:
                    malformed.pop(field)
                else:
                    malformed[field] = value
                raw_ledger = json.dumps(malformed, ensure_ascii=False).encode()
                path.write_bytes(raw_ledger)
                sim = ReferenceSimulatorV12(ledger_dir)
                result = sim.run(raw, recover_choice="resume_pending_too")
                self.assertEqual(result["status"], "fast_exit")
                self.assertEqual(result["preview_counts"]["corrupt"], 1)
                self.assertEqual(sim.recovery_menus_shown, 0)
                self.assertEqual(sim.health_writes, [])
                self.assertEqual(sim.ledger_saves, 0)
                self.assertEqual(path.read_bytes(), raw_ledger)

    def test_13_in_progress_state_vectors_and_legacy_multiline(self) -> None:
        raw = self._without_dry_run("01_single_meal.json")
        base = json.loads(self._load("12_legacy_v11_completed_ledger.json"))
        base["status"] = "in_progress"
        dt, _, _, *nutrients = base["fingerprint"].split("|")
        base["fingerprint"] = "|".join([dt, "合成\n餐别", "合成|菜名\n第二行", *nutrients])
        cases = [
            ("all_terminal", ["done", "done", "done", "done"], 0),
            ("all_not_started", ["not_started"] * 4, 4),
            ("recover_progress", ["done", "pending", "not_started", "not_started"], 3),
            ("two_pending", ["done", "pending", "pending", "not_started"], None),
            ("terminal_after_pending", ["done", "pending", "done", "not_started"], None),
            ("terminal_after_not_started", ["not_started", "done", "not_started", "not_started"], None),
            ("pending_after_not_started", ["done", "not_started", "pending", "not_started"], None),
        ]
        for case, states, expected_writes in cases:
            with self.subTest(case=case):
                directory = self.ledger_dir / case
                ledger = {**base, **dict(zip(build_shortcut.STATE_KEYS, states))}
                path = self._seed_ledger(directory, ledger)
                before = path.read_bytes()
                sim = ReferenceSimulatorV12(directory)
                result = sim.run(raw, recover_choice="resume_pending_too")
                if expected_writes is None:
                    self.assertEqual(result["status"], "fast_exit")
                    self.assertEqual(result["preview_counts"]["corrupt"], 1)
                    self.assertEqual(sim.ledger_saves, 0)
                    self.assertEqual(sim.health_writes, [])
                    self.assertEqual(path.read_bytes(), before)
                    continue
                self.assertEqual(result["results"]["success"], 1)
                self.assertEqual(len(sim.health_writes), expected_writes)
                self.assertEqual(sim.ledger_saves, expected_writes + 1)
                self.assertEqual(sim.ledger_reads, 3)
                completed = json.loads(path.read_bytes())
                self.assertEqual(completed["status"], "completed")
                self.assertTrue(completed["fingerprint"].startswith("v2|"))
                self.assertTrue(all(completed[key] == "done" for key in build_shortcut.STATE_KEYS))

    def test_14_recovery_rereads_stop_on_changed_ledger_and_stop_batch(self) -> None:
        raw = json.loads(self._without_dry_run("11_partial_failure_recovery.json"))
        base = json.loads(self._load("11_interrupted_ledger.json"))
        other = {**raw["records"][0], "id": "synthetic-later-record"}
        raw["records"].append(other)
        completed = {
            **base,
            "status": "completed",
            **dict.fromkeys(build_shortcut.STATE_KEYS, "done"),
        }
        candidates = {
            "deleted": None,
            "utf8_broken": b"\xff",
            "invalid_json": b"{",
            "corrupt_schema": {**base, "carbs_state": "unknown"},
            "completed": completed,
            "different_id": {**base, "id": "changed-id"},
            "different_fingerprint": {**base, "fingerprint": base["fingerprint"].rsplit("|", 1)[0] + "|99"},
            "different_datetime": {**base, "datetime": "2026-12-01T22:01:00+08:00"},
            "different_progress": {**base, "protein_state": "done", "carbs_state": "pending"},
        }
        for point in ("before_menu", "after_choice"):
            for case, changed in candidates.items():
                with self.subTest(point=point, case=case):
                    directory = self.ledger_dir / f"{point}-{case}"
                    path = self._seed_ledger(directory, base)
                    changed_bytes = json.dumps(changed, ensure_ascii=False).encode() if isinstance(changed, dict) else changed

                    def compete() -> None:
                        if changed_bytes is None:
                            path.unlink()
                        else:
                            path.write_bytes(changed_bytes)

                    hooks = (
                        {"on_before_stage5": compete}
                        if point == "before_menu"
                        else {"on_recovery_menu": compete}
                    )
                    sim = ReferenceSimulatorV12(directory)
                    result = sim.run(json.dumps(raw), recover_choice="resume_pending_too", **hooks)
                    self.assertEqual(result, {"status": "error", "code": "recovery_ledger_changed"})
                    self.assertEqual(sim.recovery_menus_shown, int(point == "after_choice"))
                    self.assertEqual(sim.ledger_reads, 3 + int(point == "after_choice"))
                    self.assertEqual(sim.ledger_saves, 0)
                    self.assertEqual(sim.health_writes, [])
                    self.assertFalse((directory / f"{other['id']}.json").exists())
                    if changed_bytes is None:
                        self.assertFalse(path.exists())
                    else:
                        self.assertEqual(path.read_bytes(), changed_bytes)

    def test_15_cancelled_recovery_writes_nothing_and_performs_no_post_menu_read(self) -> None:
        entry = json.loads(self._load("11_interrupted_ledger.json"))
        path = self._seed_ledger(self.ledger_dir, entry)
        before = path.read_bytes()
        sim = ReferenceSimulatorV12(self.ledger_dir)
        result = sim.run(self._without_dry_run("11_partial_failure_recovery.json"))
        self.assertEqual(result["results"]["failed_or_check"], 1)
        self.assertEqual(sim.recovery_menus_shown, 1)
        self.assertEqual(sim.ledger_reads, 2)
        self.assertEqual(sim.ledger_saves, 0)
        self.assertEqual(sim.health_writes, [])
        self.assertEqual(path.read_bytes(), before)

    def test_16_healthkit_interruption_on_either_side_of_each_commit(self) -> None:
        raw = self._without_dry_run("01_single_meal.json")
        rid = json.loads(raw)["records"][0]["id"]
        sample_types = [spec[1] for spec in build_shortcut.NUTRIENT_SPECS]
        for call in range(1, 5):
            for point in ("before", "after"):
                with self.subTest(call=call, point=point):
                    directory = self.ledger_dir / f"health-{call}-{point}"
                    interrupted = ReferenceSimulatorV12(directory, fail_health_on_call=(call, point))
                    self.assertEqual(interrupted.run(raw), {"status": "error", "code": "run_interrupted"})
                    path = directory / f"{rid}.json"
                    ledger = json.loads(path.read_bytes())
                    self.assertEqual(ledger["status"], "in_progress")
                    self.assertEqual(
                        [ledger[key] for key in build_shortcut.STATE_KEYS],
                        ["done"] * (call - 1) + ["pending"] + ["not_started"] * (4 - call),
                    )
                    recovered = ReferenceSimulatorV12(directory)
                    choice = "resume_pending_too" if point == "before" else "resume_not_started_only"
                    self.assertEqual(recovered.run(raw, recover_choice=choice)["results"]["success"], 1)
                    combined = interrupted.health_writes + recovered.health_writes
                    self.assertEqual([sample["type"] for sample in combined], sample_types)
                    self.assertEqual(json.loads(path.read_bytes())["status"], "completed")

    def test_17_save_failures_and_interruption_after_final_save(self) -> None:
        raw = self._without_dry_run("01_single_meal.json")
        rid = json.loads(raw)["records"][0]["id"]
        sample_types = [spec[1] for spec in build_shortcut.NUTRIENT_SPECS]
        for failing_save in range(1, 6):
            with self.subTest(failing_save=failing_save):
                directory = self.ledger_dir / f"save-{failing_save}"
                interrupted = ReferenceSimulatorV12(directory, fail_save_on_call=failing_save)
                result = interrupted.run(raw)
                self.assertEqual(result, {"status": "error", "code": "save_file_failed"})
                self.assertEqual(len(interrupted.health_writes), failing_save - 1)
                path = directory / f"{rid}.json"
                if failing_save == 1:
                    self.assertFalse(path.exists())
                else:
                    ledger = json.loads(path.read_bytes())
                    self.assertEqual(ledger["status"], "in_progress")
                    self.assertEqual(
                        [ledger[key] for key in build_shortcut.STATE_KEYS],
                        ["done"] * (failing_save - 2) + ["pending"] + ["not_started"] * (5 - failing_save),
                    )
                recovered = ReferenceSimulatorV12(directory)
                result = recovered.run(raw, recover_choice="resume_not_started_only")
                self.assertEqual(result["results"]["success"], 1)
                combined = interrupted.health_writes + recovered.health_writes
                self.assertEqual([sample["type"] for sample in combined], sample_types)

        done_dir = self.ledger_dir / "after-final-save"
        interrupted = ReferenceSimulatorV12(done_dir, interrupt_after_save_on_call=5)
        self.assertEqual(interrupted.run(raw), {"status": "error", "code": "run_interrupted"})
        self.assertEqual(len(interrupted.health_writes), 4)
        retry = ReferenceSimulatorV12(done_dir)
        self.assertEqual(retry.run(raw)["preview_counts"]["skip"], 1)
        self.assertEqual(retry.ledger_saves, 0)
        self.assertEqual(retry.health_writes, [])

    def test_18_full_iso_leap_day_boundary_and_midnight_offset(self) -> None:
        raw = json.loads(self._load("01_single_meal.json"))
        record = raw["records"][0]
        for value, expected in (
            ("2028-02-29T00:00:00+08:00", "dry_run_preview"),
            ("2027-02-29T00:00:00+08:00", "error"),
            ("2028-02-29T24:00:00+08:00", "error"),
        ):
            with self.subTest(value=value):
                record["datetime"] = value
                sim = ReferenceSimulatorV12(self.ledger_dir)
                result = sim.run(json.dumps(raw))
                self.assertEqual(result["status"], expected)
                self.assertEqual(sim.ledger_saves, 0)
                self.assertEqual(sim.health_writes, [])
                if expected == "dry_run_preview":
                    self.assertEqual(result["normalized"][0]["datetime"], value)
                    self.assertEqual(result["normalized"][0]["date_display"], "2028-02-29")
                    self.assertEqual(
                        int(result["normalized"][0]["fingerprint"].split("|")[1]),
                        int(parse_iso_datetime("2028-02-28T16:00:00Z").timestamp()),
                    )


if __name__ == "__main__":
    loader = unittest.defaultTestLoader
    suite = loader.loadTestsFromModule(sys.modules[__name__])
    suite.addTests(loader.discover(str(PROJECT_DIR / "tests"), pattern="test_recovery_xml.py"))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
