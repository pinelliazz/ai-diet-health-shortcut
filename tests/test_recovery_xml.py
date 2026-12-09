#!/usr/bin/env python3
"""Exercise generated Shortcut control flow with an in-memory ledger and mocked Health actions.

This interpreter covers only the project's emitted actions. It uses Python
conversions and does not emulate iOS content coercion, File Provider, or HealthKit.
Unknown actions and conditions fail loudly rather than being treated as no-ops.
"""

from copy import deepcopy
from datetime import datetime, timedelta
from pathlib import Path
import json
import operator
import plistlib
import re
import unittest


def parse_iso_datetime(value: str) -> datetime:
    # Python 3.10 fromisoformat requires an offset instead of a trailing Z.
    if isinstance(value, str) and value.endswith("Z"):
        value = value[:-1] + "+00:00"
    return datetime.fromisoformat(value)


PROJECT = Path(__file__).resolve().parents[1]
GENERATED_XML = PROJECT / "source" / "AI饮食记录.xml"
TIMESTAMP = "2026-12-01T12:40:00+08:00"
RUN_TIME = parse_iso_datetime("2026-12-01T21:30:00+08:00")
RECORD_ID = "test-synthetic-001"
NUTRIENTS = {"calories": 720, "protein": 34, "carbs": 82, "fat": 26}
STATE_KEYS = tuple(f"{name}_state" for name in NUTRIENTS)
CONFIRM = "确认写入 Apple 健康"
ORDINARY_CHOICES = (CONFIRM, "查看明细", "取消")
ORDINARY_AFTER_DETAILS = (CONFIRM, "取消")
PREVIEW_CHOICES = ("查看明细", "完成预览", "取消")
PREVIEW_AFTER_DETAILS = ("完成预览", "取消")
RECOVERY_CHOICES = ("稍后处理", "待确认项已写，只补其余", "待确认项未写，一起补写")


class InterruptedHealthAction(Exception):
    """A mocked underlying action halted the shortcut."""


class ShortcutTrace:
    def __init__(
        self,
        actions,
        files=None,
        *,
        menu=None,
        fail_save=None,
        fail_health=None,
        run_time=None,
        date_parse_overrides=None,
        corrupt_stage5_date_fn=None,
    ):
        self.actions = actions
        self.files = deepcopy(files or {})
        self.menu = menu
        self.fail_save = fail_save
        self.fail_health = fail_health
        self.run_time = run_time or RUN_TIME
        self.date_parse_overrides = dict(date_parse_overrides or {})
        self.corrupt_stage5_date_fn = corrupt_stage5_date_fn
        self.events = []
        self.rendered_ui = []
        self.variables = {}
        self.outputs = {}
        self.blocks = self._block_boundaries()
        self.exited = False
        self.save_count = 0
        self.health_count = 0
        self.current_date_reads = 0

    def _block_boundaries(self):
        stack = []
        blocks = {}
        for index, (_, params) in enumerate(self.actions):
            mode = params.get("WFControlFlowMode")
            if mode == 0:
                stack.append((index, params["GroupingIdentifier"], []))
            elif mode == 1:
                assert stack[-1][1] == params["GroupingIdentifier"]
                stack[-1][2].append(index)
            elif mode == 2:
                start, group, cases = stack.pop()
                assert group == params["GroupingIdentifier"]
                blocks[start] = index, cases
        assert not stack
        return blocks

    def _resolve(self, reference):
        match reference["Type"]:
            case "Variable":
                return self.variables[reference["VariableName"]]
            case "ActionOutput":
                return self.outputs[reference["OutputUUID"]]
            case "ExtensionInput":
                return None
        raise AssertionError(f"Unsupported reference: {reference['Type']}")

    @staticmethod
    def _text(value):
        if value is None:
            return ""
        if isinstance(value, bool):
            return "是" if value else "否"
        if isinstance(value, dict):
            return json.dumps(value, ensure_ascii=False)
        if isinstance(value, datetime):
            return value.isoformat()
        return str(value)

    def _value(self, value):
        if not isinstance(value, dict):
            return value
        match value.get("WFSerializationType"):
            case "WFTextTokenAttachment":
                return self._resolve(value["Value"])
            case "WFTextTokenString":
                contents = value["Value"]
                attachments = contents.get("attachmentsByRange", {})
                position = 0
                parts = []
                for char in contents["string"]:
                    if char == "\ufffc":
                        parts.append(self._text(self._resolve(attachments[f"{{{position}, 1}}"])))
                    else:
                        parts.append(char)
                    position += 2 if ord(char) > 0xFFFF else 1
                return "".join(parts)
        raise AssertionError(f"Unsupported value: {value}")

    def _check(self, params):
        actual = self._value(params["WFInput"]["Variable"])
        kind = params["WFCondition"]
        if kind in (100, 101):
            exists = actual is not None and actual not in ("", [], {})
            return exists if kind == 100 else not exists
        if "WFNumberValue" in params:
            compare = {0: operator.lt, 1: operator.le, 2: operator.gt, 3: operator.ge, 1003: operator.ne}
            return compare[kind](float(actual), float(self._value(params["WFNumberValue"])))
        left = self._text(actual)
        right = self._text(self._value(params["WFConditionalActionString"]))
        match kind:
            case 4:
                return left == right
            case 5:
                return left != right
            case 8:
                return left.startswith(right)
            case 99:
                return right in left
        raise AssertionError(f"Unsupported comparison: {params}")

    def run(self, payload):
        self.payload = json.dumps(payload, ensure_ascii=False)
        try:
            self._run_range(0, len(self.actions))
        except InterruptedHealthAction:
            self.exited = True
        return self

    def _run_range(self, start, stop, depth=0):
        index = start
        while index < stop and not self.exited:
            action, params = self.actions[index]
            if action == "conditional":
                end, cases = self.blocks[index]
                predicate = params.get("WFConditions")
                if predicate:
                    table = predicate["Value"]
                    checks = [self._check(item) for item in table["WFActionParameterFilterTemplates"]]
                    reducer = {0: any, 1: all}[table["WFActionParameterFilterPrefix"]]
                    valid = reducer(checks)
                else:
                    valid = self._check(params)
                if valid:
                    self._run_range(index + 1, cases[0] if cases else end, depth)
                elif cases:
                    self._run_range(cases[0] + 1, end, depth)
                index = end
            elif action == "repeat.each":
                end, _ = self.blocks[index]
                suffix = f" {depth + 1}" if depth else ""
                items = self._value(params["WFInput"])
                assert isinstance(items, list), f"Repeat expected a list, got {items!r}"
                for position, item in enumerate(items, 1):
                    self.variables[f"Repeat Item{suffix}"] = item
                    self.variables[f"Repeat Index{suffix}"] = position
                    self._run_range(index + 1, end, depth + 1)
                    if self.exited:
                        break
                index = end
            elif action == "choosefrommenu":
                end, cases = self.blocks[index]
                items = tuple(params["WFMenuItems"])
                self.rendered_ui.append(("menu", self._text(self._value(params.get("WFMenuPrompt")))))
                self.events.append(("menu", items))
                choice = self.menu(self, items) if self.menu else None
                choice = choice or (CONFIRM if CONFIRM in items else items[0])
                position = next(i for i, case in enumerate(cases) if self.actions[case][1]["WFMenuItemTitle"] == choice)
                next_case = cases[position + 1] if position + 1 < len(cases) else end
                self._run_range(cases[position] + 1, next_case, depth)
                index = end
            else:
                output = self._run_action(action, params)
                if "UUID" in params:
                    self.outputs[params["UUID"]] = output
            index += 1

    def _run_action(self, action, params):
        val = self._value
        match action:
            case "comment" | "file.createfolder":
                pass
            case "showresult":
                self.rendered_ui.append(("showresult", self._text(val(params["Text"]))))
            case "alert":
                self.events.append(("alert", params["WFAlertActionTitle"]))
                self.rendered_ui.append(("alert", self._text(val(params.get("WFAlertActionMessage")))))
            case "exit":
                self.exited = True
            case "getclipboard":
                return self.payload
            case "setvariable":
                resolved = val(params["WFInput"])
                if params["WFVariableName"] == "Record Date" and self.corrupt_stage5_date_fn is not None:
                    resolved = self.corrupt_stage5_date_fn(resolved)
                self.variables[params["WFVariableName"]] = resolved
            case "appendvariable":
                self.variables.setdefault(params["WFVariableName"], []).append(val(params["WFInput"]))
            case "gettext":
                return val(params["WFTextActionText"])
            case "number":
                return float(params["WFNumberActionNumber"])
            case "math":
                left, right = (float(val(params[key])) for key in ("WFInput", "WFMathOperand"))
                result = {
                    "-": operator.sub,
                    "+": operator.add,
                    "×": operator.mul,
                    "÷": operator.truediv,
                }[params.get("WFMathOperation", "+")](left, right)
                return int(result) if result.is_integer() else result
            case "date":
                mode = params["WFDateActionMode"]
                if mode == "Current Date":
                    self.current_date_reads += 1
                    return self.run_time
                assert mode == "Specified Date", f"Unsupported Date action mode: {mode}"
                raw_dt = val(params["WFDateActionDate"])
                if raw_dt in self.date_parse_overrides:
                    return self.date_parse_overrides[raw_dt]
                try:
                    result = parse_iso_datetime(raw_dt)
                except (TypeError, ValueError):
                    return None
                return result if result.tzinfo else result.replace(tzinfo=self.run_time.tzinfo)
            case "format.date":
                date = val(params["WFDate"])
                if isinstance(date, str):
                    date = parse_iso_datetime(date)
                local_dt = date.astimezone(self.run_time.tzinfo)
                match params["WFDateFormat"]:
                    case "yyyy-MM-dd":
                        return local_dt.strftime("%Y-%m-%d")
                    case "HH:mm:ss":
                        return local_dt.strftime("%H:%M:%S")
                    case "yyyy-MM-dd HH:mm:ss":
                        return local_dt.strftime("%Y-%m-%d %H:%M:%S")
                    case "XXXXX":
                        off = local_dt.utcoffset()
                        if off is None or off.total_seconds() == 0:
                            return "Z"
                        total_min = int(off.total_seconds() // 60)
                        sign = "+" if total_min >= 0 else "-"
                        hh, mm = divmod(abs(total_min), 60)
                        return f"{sign}{hh:02d}:{mm:02d}"
                    case "yyyy-MM-dd'T'HH:mm:ssXXXXX":
                        return local_dt.isoformat()
                raise AssertionError(f"Unsupported date format: {params['WFDateFormat']}")
            case "gettimebetweendates":
                left, right = (
                    parse_iso_datetime(value) if isinstance(value, str) else value
                    for value in (val(params[key]) for key in ("WFInput", "WFTimeUntilFromDate"))
                )
                assert params["WFTimeUntilUnit"] == "Seconds"
                return int((left - right).total_seconds())
            case "list":
                return params["WFItems"]
            case "count":
                value = val(params["WFInput"])
                if value is None:
                    return 0
                return len(value) if isinstance(value, (dict, list)) else 1
            case "dictionary":
                return {
                    val(item["WFKey"]): val(item["WFValue"])
                    for item in params["WFItems"]["Value"]["WFDictionaryFieldValueItems"]
                }
            case "detect.dictionary":
                value = val(params["WFInput"])
                if isinstance(value, str):
                    try:
                        value = json.loads(value)
                    except json.JSONDecodeError:
                        return None
                return value if isinstance(value, dict) else None
            case "getvalueforkey":
                value = val(params["WFInput"])
                return value.get(val(params["WFDictionaryKey"])) if isinstance(value, dict) else None
            case "setvalueforkey":
                value = dict(val(params["WFDictionary"]))
                value[val(params["WFDictionaryKey"])] = val(params["WFDictionaryValue"])
                return value
            case "text.match":
                flags = 0 if params["WFMatchTextCaseSensitive"] else re.IGNORECASE
                return list(re.finditer(params["WFMatchTextPattern"], val(params["text"]), flags))
            case "text.match.getgroup":
                matches = val(params["matches"])
                return matches[0].group(int(params["WFGroupIndex"])) if matches else None
            case "getitemfromlist":
                items = val(params["WFInput"])
                if items is None:
                    return None
                seq = items if isinstance(items, list) else [items]
                if not seq:
                    return None
                spec = params.get("WFItemSpecifier", "First Item")
                if spec == "First Item":
                    item = seq[0]
                    return item.group() if isinstance(item, re.Match) else item
                if spec == "Item At Index":
                    idx = int(float(val(params["WFItemIndex"])))
                    assert 1 <= idx <= len(seq), f"List index out of range: {idx} for len {len(seq)}"
                    item = seq[idx - 1]
                    return item.group() if isinstance(item, re.Match) else item
                raise AssertionError(f"Unsupported WFItemSpecifier: {spec}")
            case "documentpicker.open":
                assert params["WFShowFilePicker"] is False
                record_id = Path(val(params["WFGetFilePath"])).stem
                self.events.append(("open", record_id))
                if record_id not in self.files and params["WFFileErrorIfNotFound"]:
                    raise FileNotFoundError(record_id)
                value = self.files.get(record_id)
                return json.dumps(value, ensure_ascii=False) if isinstance(value, dict) else value
            case "setitemname":
                return val(params["WFName"]), val(params["WFInput"])
            case "documentpicker.save":
                self.save_count += 1
                file_name, raw = val(params["WFInput"])
                ledger = json.loads(raw)
                if self.save_count == self.fail_save:
                    self.events.append(("save_failed", ledger))
                    return None
                self.files[Path(file_name).stem] = ledger
                self.events.append(("save", ledger))
                return file_name
            case "health.quantity.log":
                self.health_count += 1
                quantity = params["WFQuantitySampleQuantity"]["Value"]
                sdate_param = params["WFQuantitySampleDate"]
                assert sdate_param.get("WFSerializationType") == "WFTextTokenString", (
                    f"WFQuantitySampleDate must use WFTextTokenString, got {sdate_param!r}"
                )
                att = sdate_param["Value"]["attachmentsByRange"]["{0, 1}"]
                entry = (
                    params["WFQuantitySampleType"],
                    self._resolve(quantity["Magnitude"]),
                    self._resolve(att),
                )
                if self.health_count == self.fail_health:
                    self.events.append(("health_interrupted", entry))
                    raise InterruptedHealthAction
                self.events.append(("health", entry))
            case _:
                raise AssertionError(f"Unsupported action: {action}")


class TestGeneratedRecovery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        plist = plistlib.loads(GENERATED_XML.read_bytes())
        cls.actions = [
            (action["WFWorkflowActionIdentifier"].removeprefix("is.workflow.actions."),
             action["WFWorkflowActionParameters"])
            for action in plist["WFWorkflowActions"]
        ]

    def run_trace(self, *, ledger=None, datetime=TIMESTAMP, trailing_records=(), protocol_flags=None, **kwargs):
        entry = {"id": RECORD_ID, "datetime": datetime, **NUTRIENTS}
        fields = {"version": 1, "records": [entry, *trailing_records], **(protocol_flags or {})}
        files = {RECORD_ID: ledger} if ledger is not None else {}
        return ShortcutTrace(self.actions, files, **kwargs).run(fields)

    @staticmethod
    def make_ledger(*, legacy=False, **changes):
        timestamp = int(parse_iso_datetime(TIMESTAMP).timestamp())
        fingerprint = (
            f"{TIMESTAMP}|合成样例|带换行\n及竖线|的名称|720.0|34|82|26"
            if legacy else f"v2|{timestamp}|720|34|82|26"
        )
        return {
            "id": RECORD_ID,
            "datetime": TIMESTAMP,
            "fingerprint": fingerprint,
            "status": "in_progress",
            **dict(zip(STATE_KEYS, ("done", "pending", "not_started", "not_started"))),
            **changes,
        }

    def test_date_only_leap_day_keeps_target_day_in_preview(self):
        for value, valid in (("2028-02-29", True), ("2027-02-29", False)):
            with self.subTest(value=value):
                payload = {
                    "version": 1, "dry_run": True,
                    "records": [{"id": RECORD_ID, "datetime": value, **NUTRIENTS}],
                }
                trace = ShortcutTrace(self.actions).run(payload)
                self.assertFalse(any(name in ("save", "health") for name, _ in trace.events))
                if valid:
                    self.assertEqual(trace.variables["Resolved Datetime"], f"{value}T21:30:00+08:00")
                else:
                    self.assertIn(("alert", "日期时间无法识别"), trace.events)

    def test_ordinary_path_keeps_confirmation_and_success_compact(self):
        trace = self.run_trace()
        menus = [items for action, items in trace.events if action == "menu"]
        self.assertEqual(menus, [ORDINARY_CHOICES])
        confirm_body = next(text for action, text in trace.rendered_ui if action == "menu")
        self.assertIn("预计新增", confirm_body)
        self.assertIn("720 kcal", confirm_body)
        self.assertRegex(confirm_body, r"蛋白[^\d\n]*34")
        self.assertRegex(confirm_body, r"碳水[^\d\n]*82")
        self.assertRegex(confirm_body, r"脂肪[^\d\n]*26")
        self.assertNotRegex(confirm_body, r"(?:待写|跳过|冲突|待核)\s*\d")
        self.assertLessEqual(len(confirm_body.splitlines()), 5)
        self.assertIn(("alert", "饮食记录完成"), trace.events)
        success_body = [text for action, text in trace.rendered_ui if action == "alert"][-1]
        self.assertTrue(success_body.startswith("已写入"))
        self.assertLessEqual(len(success_body.splitlines()), 3)
        self.assertNotRegex(
            "\n".join(text for _, text in trace.rendered_ui),
            r"预览|计时未开启|总耗时|\b(?:dry_run|debug_timing)\b",
        )
        self.assertLessEqual(trace.current_date_reads, 1)
        self.assertEqual(sum(action == "health" for action, _ in trace.events), 4)

    def test_ordinary_details_keeps_confirm_and_cancel_only(self):
        def review_then_cancel(_, items):
            return "查看明细" if items == ORDINARY_CHOICES else "取消"

        trace = self.run_trace(menu=review_then_cancel)
        menus = [items for action, items in trace.events if action == "menu"]
        self.assertEqual(menus, [ORDINARY_CHOICES, ORDINARY_AFTER_DETAILS])
        self.assertTrue(any(action == "showresult" and RECORD_ID in text for action, text in trace.rendered_ui))
        self.assertFalse(any(action in ("save", "health") for action, _ in trace.events))

    def test_mixed_preview_keeps_status_counts(self):
        duplicate = self.make_ledger(status="completed", **dict.fromkeys(STATE_KEYS, "done"))
        new_item = {"id": "test-synthetic-002", "datetime": TIMESTAMP, **NUTRIENTS}
        trace = self.run_trace(ledger=duplicate, trailing_records=[new_item])
        confirm_body = next(text for action, text in trace.rendered_ui if action == "menu")
        self.assertRegex(confirm_body, r"待写\s*1")
        self.assertRegex(confirm_body, r"跳过\s*1")
        self.assertRegex(confirm_body, r"冲突\s*0")
        self.assertRegex(confirm_body, r"待核\s*0")
        self.assertEqual(sum(action == "health" for action, _ in trace.events), 4)
        self.assertEqual(trace.files[RECORD_ID], duplicate)

    def test_large_mixed_batch_keeps_full_results_in_details(self):
        duplicate = self.make_ledger(status="completed", **dict.fromkeys(STATE_KEYS, "done"))
        long_description = "合成餐食明细" * 12
        new_items = [
            {"id": f"test-synthetic-00{index}", "datetime": TIMESTAMP, **NUTRIENTS, "food": long_description}
            for index in range(2, 6)
        ]

        def show_final_details(_, items):
            if "查看完整结果" in items:
                return "查看完整结果"
            return None

        trace = self.run_trace(ledger=duplicate, trailing_records=new_items, menu=show_final_details)
        menu_bodies = [text for action, text in trace.rendered_ui if action == "menu"]
        self.assertEqual(len(menu_bodies), 2)
        for body in menu_bodies:
            self.assertNotIn(long_description, body)
            self.assertLessEqual(len(body.splitlines()), 7)
            self.assertIn("另有 2 条", body)
        final_details = [text for action, text in trace.rendered_ui if action == "showresult"]
        self.assertEqual(len(final_details), 1)
        self.assertEqual(final_details[0].count(long_description), 4)
        self.assertNotIn("总耗时", final_details[0])

    def test_explicit_preview_and_debug_flags_remain_independent(self):
        for flags in (
            {"dry_run": True},
            {"dry_run": True, "debug_timing": True},
            {"debug_timing": True},
        ):
            with self.subTest(flags=flags):
                trace = self.run_trace(protocol_flags=flags)
                menus = [items for action, items in trace.events if action == "menu"]
                alerts = [title for action, title in trace.events if action == "alert"]
                rendered_text = "\n".join(text for _, text in trace.rendered_ui)
                self.assertNotIn("计时未开启", rendered_text)
                self.assertEqual("总耗时" in rendered_text, flags.get("debug_timing", False))
                self.assertEqual(trace.current_date_reads, 1 + int(flags.get("debug_timing", False)))
                if flags.get("dry_run"):
                    self.assertEqual(menus, [PREVIEW_CHOICES, PREVIEW_AFTER_DETAILS])
                    self.assertIn("预览完成", alerts)
                    self.assertFalse(any(action in ("save", "health") for action, _ in trace.events))
                else:
                    self.assertEqual(menus, [ORDINARY_CHOICES])
                    self.assertIn("饮食记录完成", alerts)
                    self.assertEqual(sum(action == "health" for action, _ in trace.events), 4)

    def test_recovery_shows_familiar_states_and_resumes_only_needed_items(self):
        ledger = self.make_ledger(
            protein_state="zero", carbs_state="pending",
            fingerprint=self.make_ledger()["fingerprint"].replace("|34|", "|0|"),
        )
        record = {"id": RECORD_ID, "datetime": TIMESTAMP, **NUTRIENTS, "protein": 0}

        def resume_if_pending_not_written(_, items):
            if items == RECOVERY_CHOICES:
                return RECOVERY_CHOICES[2]
            return None

        trace = ShortcutTrace(
            self.actions, {RECORD_ID: ledger}, menu=resume_if_pending_not_written
        ).run({"version": 1, "records": [record]})
        self.assertIn(("menu", RECOVERY_CHOICES), trace.events)
        recovery_prompt = [text for action, text in trace.rendered_ui if action == "menu"][1]
        for part in ("已写入", "零值跳过", "待确认", "尚未写入", "Apple 健康", RECORD_ID):
            self.assertIn(part, recovery_prompt)
        self.assertNotRegex(recovery_prompt, r"\b(?:pending|not_started|done|zero)\b")
        self.assertEqual([sample[1] for action, sample in trace.events if action == "health"], [82, 26])
        self.assertEqual(trace.files[RECORD_ID]["status"], "completed")
        self.assertEqual(trace.files[RECORD_ID]["protein_state"], "zero")

    def test_wal_saves_pending_before_each_health_write_and_finalizes_last(self):
        trace = self.run_trace()
        critical = [(name, value) for name, value in trace.events if name in ("save", "health")]
        self.assertEqual([name for name, _ in critical], ["save", "health"] * 4 + ["save"])
        for index, (key, expected_value) in enumerate(zip(STATE_KEYS, NUTRIENTS.values())):
            _, saved = critical[index * 2]
            _, (_, value, when) = critical[index * 2 + 1]
            self.assertEqual(saved["status"], "in_progress")
            self.assertEqual(saved[key], "pending")
            self.assertTrue(all(saved[previous] == "done" for previous in STATE_KEYS[:index]))
            self.assertEqual(value, expected_value)
            self.assertEqual(when, parse_iso_datetime(TIMESTAMP))
        self.assertEqual(critical[-1][1]["status"], "completed")
        self.assertTrue(all(critical[-1][1][key] == "done" for key in STATE_KEYS))

    def test_failed_save_and_interrupted_health_leave_recoverable_state(self):
        for failure, expected_health, pending_key in (
            ({"fail_save": 1}, 0, None),
            ({"fail_save": 2}, 1, "calories_state"),
            ({"fail_health": 2}, 1, "protein_state"),
            ({"fail_save": 5}, 4, "fat_state"),
        ):
            with self.subTest(failure=failure):
                trace = self.run_trace(**failure)
                self.assertEqual(sum(name == "health" for name, _ in trace.events), expected_health)
                self.assertNotIn(("alert", "饮食记录完成"), trace.events)
                if pending_key is None:
                    self.assertNotIn(RECORD_ID, trace.files)
                else:
                    saved = trace.files[RECORD_ID]
                    self.assertEqual(saved["status"], "in_progress")
                    self.assertEqual(saved[pending_key], "pending")

    def test_final_save_rejects_nonterminal_state(self):
        class MissingDoneTransition(ShortcutTrace):
            def _run_action(self, action, params):
                if (
                    action == "setvalueforkey"
                    and self._value(params["WFDictionaryKey"]) == "fat_state"
                    and self._value(params["WFDictionaryValue"]) == "done"
                ):
                    return self._value(params["WFDictionary"])
                return super()._run_action(action, params)

        trace = MissingDoneTransition(self.actions).run(
            {"version": 1, "records": [{"id": RECORD_ID, "datetime": TIMESTAMP, **NUTRIENTS}]}
        )
        self.assertEqual(sum(name == "health" for name, _ in trace.events), 4)
        self.assertEqual(trace.files[RECORD_ID]["status"], "in_progress")
        self.assertEqual(trace.files[RECORD_ID]["fat_state"], "pending")
        self.assertNotIn(("alert", "饮食记录完成"), trace.events)

    def test_legacy_multiline_fingerprint_remains_compatible(self):
        completed = self.make_ledger(legacy=True, status="completed", **dict.fromkeys(STATE_KEYS, "done"))
        duplicate = self.run_trace(ledger=completed)
        self.assertFalse(any(name in ("save", "health", "menu") for name, _ in duplicate.events))
        self.assertIn(("alert", "无需写入（已跳过或阻止）"), duplicate.events)
        self.assertEqual(duplicate.variables["Preview Skip Count"], 1)

        def resume(_, items):
            if items == RECOVERY_CHOICES:
                return RECOVERY_CHOICES[1]
            return None

        recovery = self.run_trace(ledger=self.make_ledger(legacy=True), menu=resume)
        self.assertIn(("menu", RECOVERY_CHOICES), recovery.events)
        amounts = [sample[1] for action, sample in recovery.events if action == "health"]
        self.assertEqual(amounts, [82, 26])
        self.assertEqual(recovery.files[RECORD_ID]["status"], "completed")
        self.assertTrue(recovery.files[RECORD_ID]["fingerprint"].startswith("v2|"))

    def test_stale_recovery_aborts_before_saving_or_writing_health(self):
        baseline = self.make_ledger()
        replacements = {
            "missing": None,
            "unparseable": "{",
            "completed": self.make_ledger(status="completed", **dict.fromkeys(STATE_KEYS, "done")),
            "other_fingerprint": self.make_ledger(fingerprint=baseline["fingerprint"].replace("|720|", "|721|")),
            "changed_states": self.make_ledger(carbs_state="pending", protein_state="done"),
            "changed_datetime": self.make_ledger(datetime="2026-12-01T12:41:00+08:00"),
            "unknown_state": self.make_ledger(fat_state="unrecognized"),
        }
        for before_menu in (True, False):
            for variant, replacement in replacements.items():
                with self.subTest(before_menu=before_menu, variant=variant):
                    def replace(trace, items):
                        if (before_menu and CONFIRM in items) or (not before_menu and items == RECOVERY_CHOICES):
                            if replacement is None:
                                trace.files.pop(RECORD_ID, None)
                            else:
                                trace.files[RECORD_ID] = deepcopy(replacement)
                        return RECOVERY_CHOICES[2] if items == RECOVERY_CHOICES else None

                    trace = self.run_trace(ledger=baseline, menu=replace)
                    self.assertFalse(any(name in ("save", "health") for name, _ in trace.events))
                    self.assertEqual(trace.files.get(RECORD_ID), replacement)
                    self.assertIn(("alert", "本地账本已变化"), trace.events)
                    self.assertEqual(("menu", RECOVERY_CHOICES) in trace.events, not before_menu)

    def test_corrupt_ledger_cannot_be_finalized(self):
        for changes in (
            {"status": "unexpected"},
            {"status": None},
            {"protein_state": "unexpected"},
            {"protein_state": None},
            {"calories_state": "pending"},
            {"fat_state": "done"},
            {"status": "completed"},
            {"id": "different-record"},
            {"datetime": ""},
        ):
            with self.subTest(changes=changes):
                baseline = self.make_ledger(**changes)
                trace = self.run_trace(ledger=baseline)
                self.assertFalse(any(name in ("save", "health") for name, _ in trace.events))
                self.assertEqual(trace.files[RECORD_ID], baseline)
                self.assertNotIn(("menu", RECOVERY_CHOICES), trace.events)
                self.assertEqual(trace.variables["Preview Conflict Count"], 1)

    def test_recovery_deferral_does_not_read_again_or_mutate_the_ledger(self):
        baseline = self.make_ledger()
        trace = self.run_trace(ledger=baseline)
        menu_index = trace.events.index(("menu", RECOVERY_CHOICES))
        self.assertEqual(sum(name == "open" for name, _ in trace.events[:menu_index]), 2)
        self.assertFalse(any(name in ("open", "save", "health") for name, _ in trace.events[menu_index + 1:]))
        self.assertEqual(trace.files[RECORD_ID], baseline)

    def test_new_record_recheck_does_not_overwrite_late_ledger(self):
        replacements = (
            self.make_ledger(legacy=True, status="completed", **dict.fromkeys(STATE_KEYS, "done")),
            self.make_ledger(),
            self.make_ledger(fat_state="invalid"),
        )
        for ledger in replacements:
            with self.subTest(ledger=ledger):
                def ledger_appears_during_confirmation(trace, items):
                    if CONFIRM in items:
                        trace.files[RECORD_ID] = deepcopy(ledger)
                    return None

                trace = self.run_trace(menu=ledger_appears_during_confirmation)
                self.assertEqual(sum(name == "open" for name, _ in trace.events), 2)
                self.assertFalse(any(name in ("save", "health") for name, _ in trace.events))
                self.assertEqual(trace.files[RECORD_ID], ledger)

    def test_stale_recovery_aborts_remaining_records_in_batch(self):
        baseline = self.make_ledger()
        later = {"id": "test-synthetic-002", "datetime": TIMESTAMP, **NUTRIENTS}

        def complete_during_recovery_menu(trace, items):
            if items == RECOVERY_CHOICES:
                trace.files[RECORD_ID] = self.make_ledger(
                    status="completed", **dict.fromkeys(STATE_KEYS, "done")
                )
                return RECOVERY_CHOICES[2]
            return None

        trace = self.run_trace(
            ledger=baseline, menu=complete_during_recovery_menu, trailing_records=[later]
        )
        self.assertIn(("alert", "本地账本已变化"), trace.events)
        self.assertFalse(any(name in ("save", "health") for name, _ in trace.events))
        self.assertNotIn(later["id"], trace.files)

    def test_date_parse_failure_forbids_healthkit_write(self):
        dec9 = parse_iso_datetime("2026-12-09T21:30:00+08:00")
        for bad_dt in ("2025-02-29", "2025-02-29T12:00:00+08:00"):
            with self.subTest(bad_dt=bad_dt):
                t = self.run_trace(datetime=bad_dt, ledger=None, run_time=dec9)
                self.assertFalse(any(name in ("save", "health", "menu") for name, _ in t.events))
                self.assertEqual(t.files, {})

        t_unparsed = self.run_trace(
            datetime="2026-12-08",
            ledger=None,
            run_time=dec9,
            date_parse_overrides={"2026-12-08 21:30:00": None},
        )
        self.assertIn(("alert", "日期时间无法识别"), t_unparsed.events)
        self.assertFalse(any(name in ("save", "health", "menu") for name, _ in t_unparsed.events))
        self.assertEqual(t_unparsed.files, {})

        t_empty_s5 = self.run_trace(
            datetime="2026-12-08",
            ledger=None,
            run_time=dec9,
            corrupt_stage5_date_fn=lambda _dt: None,
        )
        self.assertIn(("alert", "写入日期无效"), t_empty_s5.events)
        self.assertFalse(any(name in ("save", "health") for name, _ in t_empty_s5.events))
        self.assertEqual(t_empty_s5.files, {})

    def test_stage3_vs_stage5_date_mismatch_forbids_healthkit_write(self):
        dec9 = parse_iso_datetime("2026-12-09T21:30:00+08:00")
        t_drift = self.run_trace(
            datetime="2026-12-08",
            ledger=None,
            run_time=dec9,
            corrupt_stage5_date_fn=lambda _dt: dec9,
        )
        self.assertIn(("alert", "写入日期校验失败"), t_drift.events)
        self.assertFalse(any(name in ("save", "health") for name, _ in t_drift.events))
        self.assertEqual(t_drift.files, {})

        t_minor = self.run_trace(
            datetime="2026-12-08T12:30:00+08:00",
            ledger=None,
            run_time=dec9,
            corrupt_stage5_date_fn=lambda dt: dt + timedelta(seconds=60),
        )
        self.assertIn(("alert", "写入日期校验失败"), t_minor.events)
        self.assertFalse(any(name in ("save", "health") for name, _ in t_minor.events))
        self.assertEqual(t_minor.files, {})

    def test_historical_backfill_date_only_and_full_iso_write_exact_target_dates(self):
        dec9 = parse_iso_datetime("2026-12-09T21:30:00+08:00")
        cases = [
            ("2026-12-08", parse_iso_datetime("2026-12-08T21:30:00+08:00")),
            ("2026-12-08T12:30:00+08:00", parse_iso_datetime("2026-12-08T12:30:00+08:00")),
            ("2026-12-08T23:30:00-05:00", parse_iso_datetime("2026-12-08T23:30:00-05:00")),
            ("2026-12-08T04:30:00Z", parse_iso_datetime("2026-12-08T04:30:00+00:00")),
        ]
        for input_dt, expected_dt in cases:
            with self.subTest(input_dt=input_dt):
                t = self.run_trace(datetime=input_dt, ledger=None, run_time=dec9)
                health_events = [sample for action, sample in t.events if action == "health"]
                self.assertEqual(len(health_events), 4)
                for sample_type, _, sample_dt in health_events:
                    self.assertEqual(
                        int(sample_dt.timestamp()),
                        int(expected_dt.timestamp()),
                        f"{sample_type} wrote wrong epoch {sample_dt} vs {expected_dt}",
                    )
                    self.assertEqual(
                        sample_dt.astimezone(dec9.tzinfo).date(),
                        expected_dt.astimezone(dec9.tzinfo).date(),
                    )
                self.assertEqual(t.files[RECORD_ID]["status"], "completed")

    def test_mixed_multi_date_batch_assigns_each_meals_exact_date(self):
        dec9 = parse_iso_datetime("2026-12-09T21:30:00+08:00")
        meal1 = {"id": "20261207-dinner-01", "datetime": "2026-12-07", "calories": 510, "protein": 28, "carbs": 55, "fat": 18}
        meal2 = {"id": "20261208-lunch-01", "datetime": "2026-12-08T12:15:00+08:00", "calories": 640, "protein": 36, "carbs": 70, "fat": 22}
        meal3 = {"id": "20261209-breakfast-01", "datetime": "2026-12-09", "calories": 420, "protein": 20, "carbs": 48, "fat": 14}
        t = ShortcutTrace(self.actions, {}, run_time=dec9).run(
            {"version": 1, "records": [meal1, meal2, meal3]}
        )
        health_events = [sample for action, sample in t.events if action == "health"]
        self.assertEqual(len(health_events), 12)
        expected_dts = (
            [parse_iso_datetime("2026-12-07T21:30:00+08:00")] * 4
            + [parse_iso_datetime("2026-12-08T12:15:00+08:00")] * 4
            + [parse_iso_datetime("2026-12-09T21:30:00+08:00")] * 4
        )
        for (_, _, got_dt), exp_dt in zip(health_events, expected_dts):
            self.assertEqual(int(got_dt.timestamp()), int(exp_dt.timestamp()))
            self.assertEqual(got_dt.astimezone(dec9.tzinfo).date(), exp_dt.astimezone(dec9.tzinfo).date())

    def test_historical_record_duplicate_reimport_skips_safely(self):
        dec9_first = parse_iso_datetime("2026-12-09T10:15:00+08:00")
        dec9_second = parse_iso_datetime("2026-12-09T22:45:00+08:00")
        t1 = self.run_trace(datetime="2026-12-08", ledger=None, run_time=dec9_first)
        self.assertEqual(len([1 for action, _ in t1.events if action == "health"]), 4)
        self.assertTrue(t1.files[RECORD_ID]["datetime"].startswith("2026-12-08T"))

        t2 = self.run_trace(datetime="2026-12-08", ledger=t1.files[RECORD_ID], run_time=dec9_second)
        self.assertIn(("alert", "无需写入（已跳过或阻止）"), t2.events)
        self.assertFalse(any(name in ("save", "health", "menu") for name, _ in t2.events))
        self.assertEqual(t2.variables["Preview Skip Count"], 1)

    def test_xml_date_variable_wiring_uses_token_string_and_normalized_dates(self):
        health_logs = [p for a, p in self.actions if a == "health.quantity.log"]
        self.assertEqual(len(health_logs), 4)
        for p in health_logs:
            self.assertEqual(p["WFQuantitySampleDate"]["WFSerializationType"], "WFTextTokenString")
            self.assertEqual(
                p["WFQuantitySampleDate"]["Value"],
                {
                    "string": "\ufffc",
                    "attachmentsByRange": {"{0, 1}": {"Type": "Variable", "VariableName": "Record Date"}},
                },
            )
        list_gets = [
            p for a, p in self.actions
            if a == "getitemfromlist"
            and p.get("WFItemSpecifier") == "Item At Index"
            and p.get("WFInput", {}).get("Value", {}).get("VariableName") == "Normalized Dates"
        ]
        self.assertEqual(len(list_gets), 1)
        self.assertEqual(
            list_gets[0]["WFItemIndex"]["Value"],
            {"Type": "Variable", "VariableName": "Write Index"},
        )


if __name__ == "__main__":
    unittest.main()
