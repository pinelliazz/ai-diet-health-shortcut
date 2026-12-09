#!/usr/bin/env python3
"""Builder for the AI饮食记录 Apple Shortcut XML plist.

Key v1.2 upgrades over v1.1:
- Fix Stage 5 nutrient > 0 conditional runtime bug: coerce dictionary numeric strings
  via Math (+ 0) so every numeric If receives a typed Number (Calculation Result).
- Audit every numeric conditional (0/1/2/3/1003) to consume typed Number outputs only.
- Simplify required record fields from 8 to 6 (`meal` and `food` are now optional
  display-only fields and never block import).
- Date-only (`YYYY-MM-DD`) handling without noon defaults or time-picker prompts:
  combine input calendar date with shortcut run local HH:mm:ss and format with target
  date local timezone offset (handling DST and cross-midnight cleanly), while reusing
  stored timestamp when re-importing an existing valid same-day ledger ID.
- Canonical v2 fingerprint (`v2|<epoch>|<cal>|<pro>|<carb>|<fat>`) excluding optional
  `meal`/`food` and normalizing equivalent numbers (`650` == `650.0`), with backward-
  compatible parsing for legacy v1.0/v1.1 ledgers.
- Locale-safe boolean handling for `dry_run` and `debug_timing` (supports JSON `true`
  stringified as `是`/`Yes`/`true`/`1` plus raw JSON fallback) and explicit timing scope.
- Keep 5-save merged WAL, corrupt-ledger detection, Save File verification, concurrency
  re-check, duplicate-only fast exit, zero HealthKit reads, and zero network calls.
"""

from __future__ import annotations

import plistlib
import uuid
from pathlib import Path
from typing import Any

SHORTCUT_BASE_NAME = "AI饮食记录"
SHORTCUT_VERSION = "1.2.3"
SHORTCUT_DISPLAY_NAME = f"{SHORTCUT_BASE_NAME} v{SHORTCUT_VERSION}"
LEDGER_FOLDER_PATH = f"{SHORTCUT_BASE_NAME}/records"
SIGNED_SHORTCUT_FILENAME = f"{SHORTCUT_DISPLAY_NAME}.shortcut"

ICON_GLYPH_NUMBER = 62337  # appleHealthTrends
ICON_START_COLOR = 4292093695  # Green (#53CD6B)

NUTRIENT_SPECS = [
    ("calories", "Dietary Calories", "kcal", "calories_state", "Written Calories", "Norm Calories"),
    ("protein", "Protein", "g", "protein_state", "Written Protein", "Norm Protein"),
    ("carbs", "Carbohydrates", "g", "carbs_state", "Written Carbs", "Norm Carbs"),
    ("fat", "Total Fat", "g", "fat_state", "Written Fat", "Norm Fat"),
]

REQUIRED_FIELD_KEYS = ["id", "datetime", "calories", "protein", "carbs", "fat"]
MACRO_LIMITS = [("calories", "10000"), ("protein", "500"), ("carbs", "1500"), ("fat", "500")]
STATE_KEYS = ["calories_state", "protein_state", "carbs_state", "fat_state"]
# A persisted WAL can only have finished slots, at most one pending slot, then untouched slots.
TERMINAL_STATE_VECTOR_REGEX = r"(?:\|(?:done|zero)){4}(?![\s\S])"
LEDGER_STATE_VECTOR_REGEX = (
    r"^(?:completed" + TERMINAL_STATE_VECTOR_REGEX
    + r"|in_progress(?=(?:\|[a-z_]+){4}(?![\s\S]))"
    r"(?:\|(?:done|zero))*(?:\|pending)?(?:\|not_started)*(?![\s\S]))"
)
INVALID_LEDGER_SNAPSHOT = "INVALID"

ISO_DATETIME_TZ_REGEX = (
    r"^(?:\d{4})-(?:(?:0[13578]|1[02])-(?:0[1-9]|[12]\d|3[01])"
    r"|(?:0[469]|11)-(?:0[1-9]|[12]\d|30)|02-(?:0[1-9]|1\d|2[0-9]))"
    r"T(?:[01]\d|2[0-3]):[0-5]\d(?::[0-5]\d)?"
    r"(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)$"
)
ISO_DATE_ONLY_REGEX = (
    r"^(?:\d{4})-(?:(?:0[13578]|1[02])-(?:0[1-9]|[12]\d|3[01])"
    r"|(?:0[469]|11)-(?:0[1-9]|[12]\d|30)|02-(?:0[1-9]|1\d|2[0-9]))$"
)
SAFE_ID_REGEX = r"^[A-Za-z0-9][A-Za-z0-9._-]{1,63}$"
NON_NEG_NUMBER_REGEX = r"^(0|[1-9]\d*)(\.\d+)?$"
V2_FP_REGEX = (
    r"^v2\|-?\d+\|(?:0|[1-9]\d*)(?:\.\d+)?\|(?:0|[1-9]\d*)(?:\.\d+)?"
    r"\|(?:0|[1-9]\d*)(?:\.\d+)?\|(?:0|[1-9]\d*)(?:\.\d+)?$"
)
LEGACY_FP_REGEX = (
    r"^([^|]+)\|(?s:.*)\|((?:0|[1-9]\d*)(?:\.\d+)?)\|((?:0|[1-9]\d*)(?:\.\d+)?)"
    r"\|((?:0|[1-9]\d*)(?:\.\d+)?)\|((?:0|[1-9]\d*)(?:\.\d+)?)$"
)


def new_uuid() -> str:
    return str(uuid.uuid4()).upper()


def act(identifier: str, params: dict[str, Any]) -> dict[str, Any]:
    return {
        "WFWorkflowActionIdentifier": identifier,
        "WFWorkflowActionParameters": params,
    }


def out_ref(action_uuid: str, output_name: str) -> dict[str, Any]:
    return {
        "Value": {
            "OutputName": output_name,
            "OutputUUID": action_uuid,
            "Type": "ActionOutput",
        },
        "WFSerializationType": "WFTextTokenAttachment",
    }


def var_ref(var_name: str) -> dict[str, Any]:
    return {
        "Value": {
            "Type": "Variable",
            "VariableName": var_name,
        },
        "WFSerializationType": "WFTextTokenAttachment",
    }


def ext_input_ref() -> dict[str, Any]:
    return {
        "Value": {"Type": "ExtensionInput"},
        "WFSerializationType": "WFTextTokenAttachment",
    }


def cond_input(attachment: dict[str, Any]) -> dict[str, Any]:
    return {"Type": "Variable", "Variable": attachment}


def token_string(parts: list[tuple[str, Any]]) -> dict[str, Any]:
    """Build WFTextTokenString with accurate UTF-16 code-unit offsets."""
    buf: list[str] = []
    attachments: dict[str, dict[str, Any]] = {}
    utf16_pos = 0

    for kind, val in parts:
        if kind == "lit":
            s = str(val)
            buf.append(s)
            utf16_pos += len(s.encode("utf-16-le")) // 2
        elif kind == "var":
            buf.append("\ufffc")
            attachments[f"{{{utf16_pos}, 1}}"] = {
                "Type": "Variable",
                "VariableName": str(val),
            }
            utf16_pos += 1
        elif kind == "out":
            uid, name = val
            buf.append("\ufffc")
            attachments[f"{{{utf16_pos}, 1}}"] = {
                "Type": "ActionOutput",
                "OutputUUID": uid,
                "OutputName": name,
            }
            utf16_pos += 1
        elif kind == "ext":
            buf.append("\ufffc")
            attachments[f"{{{utf16_pos}, 1}}"] = {"Type": "ExtensionInput"}
            utf16_pos += 1
        else:
            raise ValueError(f"Unknown token part kind: {kind}")

    value_dict: dict[str, Any] = {"string": "".join(buf)}
    if attachments:
        value_dict["attachmentsByRange"] = attachments
    return {
        "Value": value_dict,
        "WFSerializationType": "WFTextTokenString",
    }


def tok_var(var_name: str) -> dict[str, Any]:
    return token_string([("var", var_name)])


def tok_out(uid: str, name: str) -> dict[str, Any]:
    return token_string([("out", (uid, name))])


def dict_text_item(key: str, val_parts: list[tuple[str, Any]]) -> dict[str, Any]:
    return {
        "WFItemType": 0,
        "WFKey": token_string([("lit", key)]),
        "WFValue": token_string(val_parts),
    }


class Builder:
    def __init__(self) -> None:
        self.actions: list[dict[str, Any]] = []

    def add(self, identifier: str, params: dict[str, Any]) -> str | None:
        self.actions.append(act(identifier, params))
        return params.get("UUID")

    def comment(self, text: str) -> None:
        self.add("is.workflow.actions.comment", {"WFCommentActionText": text})

    def text(self, parts: list[tuple[str, Any]]) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.gettext",
            {"UUID": uid, "WFTextActionText": token_string(parts)},
        )
        return uid

    def number(self, val: str) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.number",
            {"UUID": uid, "WFNumberActionNumber": str(val)},
        )
        return uid

    def set_var(self, name: str, attachment: dict[str, Any]) -> None:
        self.add(
            "is.workflow.actions.setvariable",
            {"WFVariableName": name, "WFInput": attachment},
        )

    def set_text_var(self, name: str, parts: list[tuple[str, Any]]) -> None:
        uid = self.text(parts)
        self.set_var(name, out_ref(uid, "Text"))

    def append_var(self, name: str, attachment: dict[str, Any]) -> None:
        self.add(
            "is.workflow.actions.appendvariable",
            {"WFVariableName": name, "WFInput": attachment},
        )

    def detect_dict(self, attachment: dict[str, Any], custom_name: str | None = None) -> str:
        uid = new_uuid()
        params: dict[str, Any] = {"UUID": uid, "WFInput": attachment}
        if custom_name:
            params["CustomOutputName"] = custom_name
        self.add("is.workflow.actions.detect.dictionary", params)
        return uid

    def get_dict_val(
        self,
        dict_attachment: dict[str, Any],
        key_parts: list[tuple[str, Any]],
        custom_name: str | None = None,
    ) -> str:
        uid = new_uuid()
        key_val: Any = (
            str(key_parts[0][1])
            if (len(key_parts) == 1 and key_parts[0][0] == "lit")
            else token_string(key_parts)
        )
        params: dict[str, Any] = {
            "UUID": uid,
            "WFDictionaryKey": key_val,
            "WFInput": dict_attachment,
        }
        if custom_name:
            params["CustomOutputName"] = custom_name
        self.add("is.workflow.actions.getvalueforkey", params)
        return uid

    def set_dict_val(
        self,
        dict_attachment: dict[str, Any],
        key_parts: list[tuple[str, Any]],
        val_parts: list[tuple[str, Any]],
    ) -> str:
        uid = new_uuid()
        key_val: Any = (
            str(key_parts[0][1])
            if (len(key_parts) == 1 and key_parts[0][0] == "lit")
            else token_string(key_parts)
        )
        self.add(
            "is.workflow.actions.setvalueforkey",
            {
                "UUID": uid,
                "WFDictionary": dict_attachment,
                "WFDictionaryKey": key_val,
                "WFDictionaryValue": token_string(val_parts),
            },
        )
        return uid

    def build_dict(self, items: list[dict[str, Any]]) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.dictionary",
            {
                "UUID": uid,
                "WFItems": {
                    "Value": {"WFDictionaryFieldValueItems": items},
                    "WFSerializationType": "WFDictionaryFieldValue",
                },
            },
        )
        return uid

    def static_list(self, items: list[str]) -> str:
        uid = new_uuid()
        self.add("is.workflow.actions.list", {"UUID": uid, "WFItems": items})
        return uid

    def count_items(self, attachment: dict[str, Any]) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.count",
            {
                "UUID": uid,
                "WFCountType": "Items",
                "WFInput": attachment,
                "Input": attachment,
            },
        )
        return uid

    def match_text(
        self,
        text_parts: list[tuple[str, Any]],
        pattern: str,
        case_sensitive: bool = True,
    ) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.text.match",
            {
                "UUID": uid,
                "text": token_string(text_parts),
                "WFMatchTextPattern": pattern,
                "WFMatchTextCaseSensitive": case_sensitive,
            },
        )
        return uid

    def match_get_group(self, match_uuid: str, group_index: int) -> str:
        uid = new_uuid()
        params: dict[str, Any] = {
            "UUID": uid,
            "matches": out_ref(match_uuid, "Matches"),
            "WFGroupIndex": str(group_index),
        }
        self.add("is.workflow.actions.text.match.getgroup", params)
        return uid

    def specified_date(self, date_parts: list[tuple[str, Any]]) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.date",
            {
                "UUID": uid,
                "WFDateActionMode": "Specified Date",
                "WFDateActionDate": token_string(date_parts),
            },
        )
        return uid

    def format_date_custom(self, date_token: dict[str, Any], fmt: str) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.format.date",
            {
                "UUID": uid,
                "WFDate": date_token,
                "WFDateFormatStyle": "Custom",
                "WFDateFormat": fmt,
            },
        )
        return uid

    def seconds_between(self, later_token: dict[str, Any], earlier_token: dict[str, Any]) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.gettimebetweendates",
            {
                "UUID": uid,
                "WFInput": later_token,
                "WFTimeUntilFromDate": earlier_token,
                "WFTimeUntilUnit": "Seconds",
            },
        )
        return uid

    def math_op(
        self,
        left: dict[str, Any],
        right: dict[str, Any] | str,
        op: str | None = None,
    ) -> str:
        uid = new_uuid()
        params: dict[str, Any] = {
            "UUID": uid,
            "WFInput": left,
            "WFMathOperand": right,
        }
        if op is not None:
            params["WFMathOperation"] = op
        self.add("is.workflow.actions.math", params)
        return uid

    def coerce_number(self, attachment: dict[str, Any]) -> str:
        """Coerce any numeric text/dict output into a typed Number via Math (+ 0)."""
        return self.math_op(attachment, "0")

    def add_to_number_var(self, var_name: str, delta: dict[str, Any] | str) -> None:
        uid = self.math_op(var_ref(var_name), delta)
        self.set_var(var_name, out_ref(uid, "Calculation Result"))

    def show_alert(
        self,
        title: str,
        msg_parts: list[tuple[str, Any]],
        cancel_shown: bool = False,
    ) -> None:
        self.add(
            "is.workflow.actions.alert",
            {
                "WFAlertActionTitle": title,
                "WFAlertActionMessage": token_string(msg_parts),
                "WFAlertActionCancelButtonShown": cancel_shown,
            },
        )

    def show_result(self, parts: list[tuple[str, Any]]) -> None:
        self.add(
            "is.workflow.actions.showresult",
            {"Text": token_string(parts)},
        )

    def exit_shortcut(self) -> None:
        self.add("is.workflow.actions.exit", {})

    def fail_and_exit(self, title: str, msg_parts: list[tuple[str, Any]]) -> None:
        self.show_alert(title, msg_parts, cancel_shown=False)
        self.exit_shortcut()

    def if_start(
        self,
        group_uuid: str,
        code: int,
        input_att: dict[str, Any],
        str_val: Any = None,
        num_val: str | None = None,
        wiring_comment: str | None = None,
    ) -> None:
        if wiring_comment:
            self.comment(wiring_comment)
        params: dict[str, Any] = {
            "GroupingIdentifier": group_uuid,
            "WFControlFlowMode": 0,
            "WFCondition": code,
            "WFInput": cond_input(input_att),
        }
        if str_val is not None:
            params["WFConditionalActionString"] = str_val
        if num_val is not None:
            params["WFNumberValue"] = num_val
        self.add("is.workflow.actions.conditional", params)

    def if_multi_start(
        self,
        group_uuid: str,
        prefix: int,
        templates: list[dict[str, Any]],
        wiring_comment: str,
    ) -> None:
        self.comment(wiring_comment)
        self.add(
            "is.workflow.actions.conditional",
            {
                "GroupingIdentifier": group_uuid,
                "WFControlFlowMode": 0,
                "WFConditions": {
                    "Value": {
                        "WFActionParameterFilterPrefix": prefix,
                        "WFActionParameterFilterTemplates": templates,
                        "WFContentPredicateBoundedDate": False,
                    },
                    "WFSerializationType": "WFContentPredicateTableTemplate",
                },
            },
        )

    def if_else(self, group_uuid: str) -> None:
        self.add(
            "is.workflow.actions.conditional",
            {"GroupingIdentifier": group_uuid, "WFControlFlowMode": 1},
        )

    def if_end(self, group_uuid: str) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.conditional",
            {"UUID": uid, "GroupingIdentifier": group_uuid, "WFControlFlowMode": 2},
        )
        return uid

    def repeat_each_start(self, group_uuid: str, input_att: dict[str, Any], wiring_comment: str) -> None:
        self.comment(wiring_comment)
        self.add(
            "is.workflow.actions.repeat.each",
            {
                "GroupingIdentifier": group_uuid,
                "WFControlFlowMode": 0,
                "WFInput": input_att,
            },
        )

    def repeat_each_end(self, group_uuid: str) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.repeat.each",
            {"UUID": uid, "GroupingIdentifier": group_uuid, "WFControlFlowMode": 2},
        )
        return uid

    def menu_start(
        self,
        group_uuid: str,
        prompt_parts: list[tuple[str, Any]],
        items: list[str],
        wiring_comment: str,
    ) -> None:
        self.comment(wiring_comment)
        self.add(
            "is.workflow.actions.choosefrommenu",
            {
                "GroupingIdentifier": group_uuid,
                "WFControlFlowMode": 0,
                "WFMenuPrompt": token_string(prompt_parts),
                "WFMenuItems": items,
            },
        )

    def menu_case(self, group_uuid: str, title: str) -> None:
        self.add(
            "is.workflow.actions.choosefrommenu",
            {
                "GroupingIdentifier": group_uuid,
                "WFControlFlowMode": 1,
                "WFMenuItemTitle": title,
            },
        )

    def menu_end(self, group_uuid: str) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.choosefrommenu",
            {"UUID": uid, "GroupingIdentifier": group_uuid, "WFControlFlowMode": 2},
        )
        return uid

    def open_ledger_file(self, id_parts: list[tuple[str, Any]]) -> str:
        uid = new_uuid()
        self.add(
            "is.workflow.actions.documentpicker.open",
            {
                "UUID": uid,
                "WFFileErrorIfNotFound": False,
                "WFShowFilePicker": False,
                "WFGetFilePath": token_string(
                    [("lit", f"{LEDGER_FOLDER_PATH}/"), *id_parts, ("lit", ".json")]
                ),
            },
        )
        return uid

    def save_ledger_and_verify(self, dict_var: str, id_parts: list[tuple[str, Any]]) -> None:
        """Persist Ledger Entry to disk and abort loudly if Save File fails."""
        txt_uid = self.text([("var", dict_var)])
        name_uid = new_uuid()
        self.add(
            "is.workflow.actions.setitemname",
            {
                "UUID": name_uid,
                "WFInput": out_ref(txt_uid, "Text"),
                "WFName": token_string([*id_parts, ("lit", ".json")]),
            },
        )
        save_uid = new_uuid()
        self.add(
            "is.workflow.actions.documentpicker.save",
            {
                "UUID": save_uid,
                "WFInput": out_ref(name_uid, "Renamed Item"),
                "WFAskWhereToSave": False,
                "WFSaveFileOverwrite": True,
                "WFFileDestinationPath": f"{LEDGER_FOLDER_PATH}/",
            },
        )
        g_save = new_uuid()
        self.if_start(
            g_save,
            101,
            out_ref(save_uid, "Saved File"),
            wiring_comment="- Input checks Saved File returned by Save File before Health write",
        )
        self.fail_and_exit(
            "本地账本写入失败",
            [
                ("lit", "无法保存记录「"),
                *id_parts,
                ("lit", "」的本地状态账本，为防止未记账导致重复写入，已安全中止操作。"),
            ],
        )
        self.if_end(g_save)

    def log_health(self, sample_type: str, unit: str, val_att: dict[str, Any], date_var: str) -> None:
        uid = new_uuid()
        val_inner = val_att.get("Value")
        if not isinstance(val_inner, dict) or val_inner.get("Type") not in ("ActionOutput", "Variable"):
            raise ValueError(f"Expected ActionOutput or Variable attachment for Magnitude, got: {val_att!r}")
        mag_val = dict(val_inner)
        self.add(
            "is.workflow.actions.health.quantity.log",
            {
                "UUID": uid,
                "WFQuantitySampleType": sample_type,
                "WFQuantitySampleQuantity": {
                    "Value": {
                        "Magnitude": mag_val,
                        "Unit": unit,
                    },
                    "WFSerializationType": "WFQuantityFieldValue",
                },
                "WFQuantitySampleDate": tok_var(date_var),
            },
        )

    def verify_full_iso_date(self, iso_var: str, parsed_date_uid: str) -> None:
        """Verify a full ISO 8601 datetime parses to exact calendar day and UTC epoch."""
        u_iso_m = self.match_text(
            [("var", iso_var)],
            r"^(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?(Z|([+-])(\d{2}):(\d{2}))$",
        )
        u_iso_mc = self.count_items(out_ref(u_iso_m, "Matches"))
        g_iso_ok = new_uuid()
        self.if_start(
            g_iso_ok,
            0,
            out_ref(u_iso_mc, "Count"),
            num_val="1",
            wiring_comment=f"- Input checks {iso_var} matched ISO 8601 components before epoch verification",
        )
        self.fail_and_exit(
            "日期时间格式非法",
            [("lit", "第 "), ("var", "Current Index"), ("lit", " 条 datetime「"), ("var", iso_var), ("lit", "」无法拆解时间与时区。")],
        )
        self.if_end(g_iso_ok)

        u_ymd = self.match_get_group(u_iso_m, 1)
        u_hh = self.match_get_group(u_iso_m, 2)
        u_mm = self.match_get_group(u_iso_m, 3)
        u_ss = self.match_get_group(u_iso_m, 4)
        u_tz = self.match_get_group(u_iso_m, 5)
        u_tz_sign = self.match_get_group(u_iso_m, 6)
        u_tz_h = self.match_get_group(u_iso_m, 7)
        u_tz_m = self.match_get_group(u_iso_m, 8)

        self.set_text_var("ISO Sec Str", [("lit", "00")])
        g_has_ss = new_uuid()
        self.if_start(
            g_has_ss,
            100,
            out_ref(u_ss, "Text"),
            wiring_comment="- Input checks optional ISO seconds group is present",
        )
        self.set_text_var("ISO Sec Str", [("out", (u_ss, "Text"))])
        self.if_end(g_has_ss)

        u_zero_off = self.number("0")
        self.set_var("Input Offset Secs", out_ref(u_zero_off, "Number"))
        u_tz_t = self.text([("out", (u_tz, "Text"))])
        g_tz_z = new_uuid()
        self.if_start(
            g_tz_z,
            5,
            out_ref(u_tz_t, "Text"),
            str_val="Z",
            wiring_comment="- Input checks ISO timezone != Z before computing offset seconds",
        )
        u_in_h = self.coerce_number(out_ref(u_tz_h, "Text"))
        u_in_h_s = self.math_op(out_ref(u_in_h, "Calculation Result"), "3600", op="×")
        u_in_m = self.coerce_number(out_ref(u_tz_m, "Text"))
        u_in_m_s = self.math_op(out_ref(u_in_m, "Calculation Result"), "60", op="×")
        u_in_abs = self.math_op(
            out_ref(u_in_h_s, "Calculation Result"),
            out_ref(u_in_m_s, "Calculation Result"),
        )
        u_tz_sign_t = self.text([("out", (u_tz_sign, "Text"))])
        g_tz_neg = new_uuid()
        self.if_start(
            g_tz_neg,
            4,
            out_ref(u_tz_sign_t, "Text"),
            str_val="-",
            wiring_comment="- Input checks ISO timezone sign == '-'",
        )
        u_in_neg = self.math_op(
            out_ref(u_zero_off, "Number"),
            out_ref(u_in_abs, "Calculation Result"),
            op="-",
        )
        self.set_var("Input Offset Secs", out_ref(u_in_neg, "Calculation Result"))
        self.if_else(g_tz_neg)
        self.set_var("Input Offset Secs", out_ref(u_in_abs, "Calculation Result"))
        self.if_end(g_tz_neg)
        self.if_end(g_tz_z)

        u_noon_txt = self.text([("out", (u_ymd, "Text")), ("lit", " 12:00:00")])
        u_noon = self.specified_date([("out", (u_noon_txt, "Text"))])
        g_noon_ok = new_uuid()
        self.if_start(
            g_noon_ok,
            101,
            out_ref(u_noon, "Date"),
            wiring_comment="- Input checks Date output parsed from noon calendar anchor",
        )
        self.fail_and_exit(
            "日期不合法",
            [("lit", "第 "), ("var", "Current Index"), ("lit", " 条日期「"), ("out", (u_ymd, "Text")), ("lit", "」无法解析。")],
        )
        self.if_end(g_noon_ok)

        u_noon_chk = self.format_date_custom(tok_out(u_noon, "Date"), "yyyy-MM-dd HH:mm:ss")
        u_noon_chk_t = self.text([("out", (u_noon_chk, "Formatted Date"))])
        g_noon_cal = new_uuid()
        self.if_start(
            g_noon_cal,
            5,
            out_ref(u_noon_chk_t, "Text"),
            str_val=tok_out(u_noon_txt, "Text"),
            wiring_comment="- Input verifies noon anchor local calendar date matches input YYYY-MM-DD",
        )
        self.fail_and_exit(
            "日期不合法",
            [("lit", "第 "), ("var", "Current Index"), ("lit", " 条日期「"), ("out", (u_ymd, "Text")), ("lit", "」不是有效公历日期。")],
        )
        self.if_end(g_noon_cal)

        u_noon_tz = self.format_date_custom(tok_out(u_noon, "Date"), "XXXXX")
        u_noon_tz_t = self.text([("out", (u_noon_tz, "Formatted Date"))])
        self.set_var("Local Noon Offset Secs", out_ref(u_zero_off, "Number"))
        g_loc_z = new_uuid()
        self.if_start(
            g_loc_z,
            5,
            out_ref(u_noon_tz_t, "Text"),
            str_val="Z",
            wiring_comment="- Input checks local noon timezone != Z",
        )
        u_loc_m = self.match_text([("out", (u_noon_tz_t, "Text"))], r"^([+-])(\d{2}):(\d{2})$")
        u_loc_mc = self.count_items(out_ref(u_loc_m, "Matches"))
        g_loc_m_ok = new_uuid()
        self.if_start(
            g_loc_m_ok,
            0,
            out_ref(u_loc_mc, "Count"),
            num_val="1",
            wiring_comment="- Input checks local timezone offset matched ±HH:MM",
        )
        self.fail_and_exit(
            "本地时区无法识别",
            [("lit", "无法识别日期所在本地时区偏移："), ("out", (u_noon_tz_t, "Text"))],
        )
        self.if_end(g_loc_m_ok)

        u_loc_sgn = self.match_get_group(u_loc_m, 1)
        u_loc_h = self.match_get_group(u_loc_m, 2)
        u_loc_min = self.match_get_group(u_loc_m, 3)
        u_lh_n = self.coerce_number(out_ref(u_loc_h, "Text"))
        u_lh_s = self.math_op(out_ref(u_lh_n, "Calculation Result"), "3600", op="×")
        u_lm_n = self.coerce_number(out_ref(u_loc_min, "Text"))
        u_lm_s = self.math_op(out_ref(u_lm_n, "Calculation Result"), "60", op="×")
        u_loc_abs = self.math_op(
            out_ref(u_lh_s, "Calculation Result"),
            out_ref(u_lm_s, "Calculation Result"),
        )
        u_loc_sgn_t = self.text([("out", (u_loc_sgn, "Text"))])
        g_loc_neg = new_uuid()
        self.if_start(
            g_loc_neg,
            4,
            out_ref(u_loc_sgn_t, "Text"),
            str_val="-",
            wiring_comment="- Input checks local timezone offset sign == '-'",
        )
        u_loc_neg = self.math_op(
            out_ref(u_zero_off, "Number"),
            out_ref(u_loc_abs, "Calculation Result"),
            op="-",
        )
        self.set_var("Local Noon Offset Secs", out_ref(u_loc_neg, "Calculation Result"))
        self.if_else(g_loc_neg)
        self.set_var("Local Noon Offset Secs", out_ref(u_loc_abs, "Calculation Result"))
        self.if_end(g_loc_neg)
        self.if_end(g_loc_z)

        u_noon_ep = self.seconds_between(tok_out(u_noon, "Date"), tok_var("Epoch Origin"))
        u_loc_day_mid = self.math_op(out_ref(u_noon_ep, "Time Between Dates"), "43200", op="-")
        u_utc_day_mid = self.math_op(
            out_ref(u_loc_day_mid, "Calculation Result"),
            var_ref("Local Noon Offset Secs"),
        )
        u_wh_n = self.coerce_number(out_ref(u_hh, "Text"))
        u_wh_s = self.math_op(out_ref(u_wh_n, "Calculation Result"), "3600", op="×")
        u_wm_n = self.coerce_number(out_ref(u_mm, "Text"))
        u_wm_s = self.math_op(out_ref(u_wm_n, "Calculation Result"), "60", op="×")
        u_ws_n = self.coerce_number(var_ref("ISO Sec Str"))
        u_wall_hm = self.math_op(
            out_ref(u_wh_s, "Calculation Result"),
            out_ref(u_wm_s, "Calculation Result"),
        )
        u_wall_secs = self.math_op(
            out_ref(u_wall_hm, "Calculation Result"),
            out_ref(u_ws_n, "Calculation Result"),
        )
        u_local_epoch = self.math_op(
            out_ref(u_utc_day_mid, "Calculation Result"),
            out_ref(u_wall_secs, "Calculation Result"),
        )
        u_exp_epoch = self.math_op(
            out_ref(u_local_epoch, "Calculation Result"),
            var_ref("Input Offset Secs"),
            op="-",
        )
        u_exp_epoch_t = self.text([("out", (u_exp_epoch, "Calculation Result"))])

        u_act_epoch = self.seconds_between(tok_out(parsed_date_uid, "Date"), tok_var("Epoch Origin"))
        u_act_epoch_t = self.text([("out", (u_act_epoch, "Time Between Dates"))])
        g_iso_ep = new_uuid()
        self.if_start(
            g_iso_ep,
            5,
            out_ref(u_act_epoch_t, "Text"),
            str_val=tok_out(u_exp_epoch_t, "Text"),
            wiring_comment="- Input verifies parsed full ISO Date epoch matches expected absolute UTC epoch",
        )
        self.fail_and_exit(
            "日期时间解析不一致",
            [("lit", "第 "), ("var", "Current Index"), ("lit", " 条时间「"), ("var", iso_var), ("lit", "」解析结果与目标绝对时间不一致，已安全中止。")],
        )
        self.if_end(g_iso_ep)

    def canonicalize_stored_fingerprint(
        self, fp_raw_var: str, out_fp_var: str, out_valid_var: str
    ) -> None:
        """Normalize stored v2 or legacy v1.0/v1.1 fingerprint into canonical v2 format."""
        self.set_text_var(out_fp_var, [("lit", "INVALID")])
        self.set_text_var(out_valid_var, [("lit", "0")])

        g_is_v2 = new_uuid()
        self.if_start(
            g_is_v2,
            8,  # begins with
            var_ref(fp_raw_var),
            str_val="v2|",
            wiring_comment=f"- Input checks whether {fp_raw_var} uses canonical v2 fingerprint format",
        )
        u_v2_m = self.match_text([("var", fp_raw_var)], V2_FP_REGEX)
        u_v2_cnt = self.count_items(out_ref(u_v2_m, "Matches"))
        g_v2_ok = new_uuid()
        self.if_start(
            g_v2_ok,
            2,
            out_ref(u_v2_cnt, "Count"),
            num_val="0",
            wiring_comment="- Input verifies Matches count > 0 for canonical v2 fingerprint syntax",
        )
        self.set_text_var(out_fp_var, [("var", fp_raw_var)])
        self.set_text_var(out_valid_var, [("lit", "1")])
        self.if_end(g_v2_ok)

        self.if_else(g_is_v2)
        u_leg_m = self.match_text([("var", fp_raw_var)], LEGACY_FP_REGEX)
        u_leg_cnt = self.count_items(out_ref(u_leg_m, "Matches"))
        g_leg_ok = new_uuid()
        self.if_start(
            g_leg_ok,
            2,
            out_ref(u_leg_cnt, "Count"),
            num_val="0",
            wiring_comment="- Input checks Matches count > 0 for legacy v1.0/v1.1 fingerprint compatibility",
        )
        u_g1 = self.match_get_group(u_leg_m, 1)
        u_g2 = self.match_get_group(u_leg_m, 2)
        u_g3 = self.match_get_group(u_leg_m, 3)
        u_g4 = self.match_get_group(u_leg_m, 4)
        u_g5 = self.match_get_group(u_leg_m, 5)
        u_ldt = self.specified_date([("out", (u_g1, "Text"))])
        g_ldt_ok = new_uuid()
        self.if_start(
            g_ldt_ok,
            100,
            out_ref(u_ldt, "Date"),
            wiring_comment="- Input checks Date output parsed from legacy fingerprint timestamp",
        )
        u_lep = self.seconds_between(tok_out(u_ldt, "Date"), tok_var("Epoch Origin"))
        u_nc = self.coerce_number(out_ref(u_g2, "Text"))
        u_np = self.coerce_number(out_ref(u_g3, "Text"))
        u_ncb = self.coerce_number(out_ref(u_g4, "Text"))
        u_nf = self.coerce_number(out_ref(u_g5, "Text"))
        self.set_text_var(
            out_fp_var,
            [
                ("lit", "v2|"),
                ("out", (u_lep, "Time Between Dates")),
                ("lit", "|"),
                ("out", (u_nc, "Calculation Result")),
                ("lit", "|"),
                ("out", (u_np, "Calculation Result")),
                ("lit", "|"),
                ("out", (u_ncb, "Calculation Result")),
                ("lit", "|"),
                ("out", (u_nf, "Calculation Result")),
            ],
        )
        self.set_text_var(out_valid_var, [("lit", "1")])
        self.if_end(g_ldt_ok)
        self.if_end(g_leg_ok)
        self.if_end(g_is_v2)

    def ledger_state_parts(self, ledger: dict[str, Any]) -> list[tuple[str, Any]]:
        parts: list[tuple[str, Any]] = []
        for key in STATE_KEYS:
            state = self.get_dict_val(ledger, [("lit", key)], custom_name=key)
            parts.extend([("lit", "|"), ("out", (state, key))])
        return parts

    def inspect_ledger(self, file_uid: str, expected_id: dict[str, Any]) -> str:
        """Populate shared read results and return the parsed dictionary's UUID."""
        self.set_text_var("Ledger Snapshot", [("lit", INVALID_LEDGER_SNAPSHOT)])
        g_file = new_uuid()
        self.if_start(
            g_file, 100, out_ref(file_uid, "File"),
            wiring_comment="- Input checks File is available before inspecting its contents",
        )
        ledger_uid = self.detect_dict(out_ref(file_uid, "File"), custom_name="Inspected Ledger")
        ledger = out_ref(ledger_uid, "Inspected Ledger")
        g_dict = new_uuid()
        self.if_start(
            g_dict, 100, ledger,
            wiring_comment="- Input checks Inspected Ledger contains a parsed dictionary",
        )
        for key, name in (
            ("id", "Ledger ID"),
            ("datetime", "Ledger Datetime"),
            ("status", "Ledger Status"),
            ("fingerprint", "Ledger Raw Fingerprint"),
        ):
            uid = self.get_dict_val(ledger, [("lit", key)], custom_name=name)
            self.set_text_var(name, [("out", (uid, name))])

        vector = self.text([("var", "Ledger Status"), *self.ledger_state_parts(ledger)])
        matches = self.match_text([("out", (vector, "Text"))], LEDGER_STATE_VECTOR_REGEX)
        count = self.count_items(out_ref(matches, "Matches"))
        g_id = new_uuid()
        self.if_start(
            g_id, 4, var_ref("Ledger ID"), str_val=expected_id,
            wiring_comment="- Input checks the stored ledger ID matches this record",
        )
        g_schema = new_uuid()
        self.if_multi_start(
            g_schema, 1,
            [
                {"WFCondition": 100, "WFInput": cond_input(var_ref("Ledger Datetime"))},
                {"WFCondition": 100, "WFInput": cond_input(var_ref("Ledger Raw Fingerprint"))},
                {"WFCondition": 2, "WFInput": cond_input(out_ref(count, "Count")), "WFNumberValue": "0"},
            ],
            wiring_comment="- Input checks for a timestamp, fingerprint, and four ordered nutrient states",
        )
        self.canonicalize_stored_fingerprint("Ledger Raw Fingerprint", "Ledger Canonical FP", "Ledger FP Valid")
        g_fp = new_uuid()
        self.if_start(
            g_fp, 4, var_ref("Ledger FP Valid"), str_val="1",
            wiring_comment="- Input checks legacy or current ledger fingerprint is valid before taking its snapshot",
        )
        self.set_text_var(
            "Ledger Snapshot",
            [
                ("var", "Ledger Canonical FP"),
                ("lit", "\n"),
                ("var", "Ledger Datetime"),
                ("lit", "\n"),
                ("out", (vector, "Text")),
            ],
        )
        self.if_end(g_fp)
        self.if_end(g_schema)
        self.if_end(g_id)
        self.if_end(g_dict)
        self.if_end(g_file)
        return ledger_uid

    def load_recovery_ledger(self, id_uid: str, snapshot_uid: str) -> None:
        """Require the same inspected state before showing or acting on a recovery choice."""
        file_uid = self.open_ledger_file([("out", (id_uid, "W ID"))])
        ledger_uid = self.inspect_ledger(file_uid, tok_out(id_uid, "W ID"))
        # Only a valid preflight snapshot can reach recovery, so INVALID never matches it.
        g_changed = new_uuid()
        self.if_start(
            g_changed, 5, var_ref("Ledger Snapshot"),
            str_val=tok_out(snapshot_uid, "W Ledger Snapshot"),
            wiring_comment="- Input checks for a missing, corrupt, or changed ledger before allowing recovery",
        )
        self.fail_and_exit(
            "本地账本已变化",
            [
                ("lit", "记录「"), ("out", (id_uid, "W ID")),
                ("lit", "」的账本缺失、损坏或已更新。该记录未继续写入，本批次已停止。"),
            ],
        )
        self.if_end(g_changed)
        self.set_var("Ledger Entry", out_ref(ledger_uid, "Inspected Ledger"))

    def render_reports(self, summary: list[tuple[str, Any]], details: list[tuple[str, Any]]) -> None:
        """Prepare both report views and append elapsed time only when requested."""
        self.set_text_var("Report Summary", summary)
        self.set_text_var("Report Details", details)
        g_tm = new_uuid()
        self.if_start(
            g_tm,
            4,
            var_ref("Show Timing"),
            str_val="1",
            wiring_comment="- Input checks Show Timing to optionally calculate total elapsed seconds",
        )
        u_end_dt = new_uuid()
        self.add(
            "is.workflow.actions.date",
            {"UUID": u_end_dt, "WFDateActionMode": "Current Date"},
        )
        u_diff = self.seconds_between(tok_out(u_end_dt, "Date"), tok_var("Start Time"))
        for name in ("Report Summary", "Report Details"):
            self.set_text_var(
                name,
                [
                    ("var", name),
                    ("lit", "\n总耗时："),
                    ("out", (u_diff, "Time Between Dates")),
                    ("lit", " 秒（含确认与授权等待）"),
                ],
            )
        self.if_end(g_tm)


def build_shortcut_plist() -> dict[str, Any]:
    b = Builder()

    # ------------------------------------------------------------------
    # Required Header Comments
    # ------------------------------------------------------------------
    b.comment(
        f"{SHORTCUT_DISPLAY_NAME}：把 AI 助手生成的饮食记录导入 Apple 健康。"
        "修复历史饮食补录写入健康应用时的日期参数序列化类型导致回退为当天的问题，"
        "补齐完整 ISO 绝对时间校验与正式写入前日期/指纹一致性守卫，"
        "同时保留 6 项必填字段、仅日期本地时间拼装与兼容旧版账本的 v2 规范指纹。\n"
        "ALLOW_DATETIME_FORMAT\nALLOW_MANUAL_UNIT_CONVERSION"
    )
    b.comment(
        "Shortcuts generated by Shortcuts Playground. May contain mistakes. "
        "Always check the shortcut's actions first.\n\n"
        "This shortcut was created via the following user prompt:\n\n"
        f"> {SHORTCUT_DISPLAY_NAME}：修复历史补录 HealthKit 日期绑定与写入前日期校验，保留本地去重与中断恢复。"
    )

    u_start_dt = new_uuid()
    b.add("is.workflow.actions.date", {"UUID": u_start_dt, "WFDateActionMode": "Current Date"})
    b.set_var("Start Time", out_ref(u_start_dt, "Date"))
    u_run_time = b.format_date_custom(tok_var("Start Time"), "HH:mm:ss")
    b.set_var("Run Local Time", out_ref(u_run_time, "Formatted Date"))
    u_epoch_origin = b.specified_date([("lit", "1970-01-01T00:00:00+00:00")])
    b.set_var("Epoch Origin", out_ref(u_epoch_origin, "Date"))

    # ------------------------------------------------------------------
    # Stage 1: Input Acquisition (URL Scheme / Share Sheet > Clipboard)
    # ------------------------------------------------------------------
    b.comment("--- 阶段一：按优先级读取输入（外部传入 > 剪贴板） ---")
    g_input = new_uuid()
    b.if_start(
        g_input,
        100,
        ext_input_ref(),
        wiring_comment="- Input checks Shortcut Input from URL Scheme or Share Sheet",
    )
    b.set_text_var("Raw Input", [("ext", None)])
    b.if_else(g_input)
    u_clip = new_uuid()
    b.add("is.workflow.actions.getclipboard", {"UUID": u_clip})
    g_clip = new_uuid()
    b.if_start(
        g_clip,
        100,
        out_ref(u_clip, "Clipboard"),
        wiring_comment="- Input checks Clipboard from Get Clipboard",
    )
    b.set_text_var("Raw Input", [("out", (u_clip, "Clipboard"))])
    b.if_else(g_clip)
    b.fail_and_exit(
        "未检测到饮食数据",
        [
            ("lit", "请先复制 ChatGPT 生成的饮食 JSON 到剪贴板，再运行本快捷指令；"
                    "也可通过 Safari 链接或分享菜单传入。")
        ],
    )
    b.if_end(g_clip)
    b.if_end(g_input)

    # ------------------------------------------------------------------
    # Stage 2: JSON, Protocol Version & Locale-Safe Boolean Flags
    # ------------------------------------------------------------------
    b.comment("--- 阶段二：校验 JSON 格式、协议版本与多语言布尔开关 ---")
    u_json_brace = b.match_text([("var", "Raw Input")], r"^\s*\{")
    u_brace_cnt = b.count_items(out_ref(u_json_brace, "Matches"))
    g_brace = new_uuid()
    b.if_start(
        g_brace,
        0,
        out_ref(u_brace_cnt, "Count"),
        num_val="1",
        wiring_comment="- Input checks Match Text count to verify JSON object opening brace",
    )
    b.fail_and_exit("JSON 格式无效", [("lit", "输入内容不是有效的 JSON 对象（必须以 { 开头）。")])
    b.if_end(g_brace)

    u_payload = b.detect_dict(var_ref("Raw Input"), custom_name="Payload")
    g_payload = new_uuid()
    b.if_start(
        g_payload,
        101,
        out_ref(u_payload, "Payload"),
        wiring_comment="- Input checks Payload dictionary parsed cleanly",
    )
    b.fail_and_exit("JSON 解析失败", [("lit", "无法解析 JSON 字典，请检查格式或字符编码。")])
    b.if_end(g_payload)

    u_ver = b.get_dict_val(out_ref(u_payload, "Payload"), [("lit", "version")], custom_name="Protocol Version")
    u_ver_t = b.text([("out", (u_ver, "Protocol Version"))])
    g_ver = new_uuid()
    b.if_start(
        g_ver,
        5,
        out_ref(u_ver_t, "Text"),
        str_val="1",
        wiring_comment="- Input checks Version text extracted from Payload equals 1",
    )
    b.fail_and_exit("协议版本不受支持", [("lit", "仅支持 version=1，当前为："), ("out", (u_ver_t, "Text"))])
    b.if_end(g_ver)

    for field_key, tmp_var, flag_var in [
        ("dry_run", "Dry Run Text", "Is Dry Run"),
        ("debug_timing", "Timing Flag Text", "Show Timing"),
    ]:
        b.set_text_var(flag_var, [("lit", "0")])
        u_fl = b.get_dict_val(out_ref(u_payload, "Payload"), [("lit", field_key)], custom_name=tmp_var)
        g_fl_exists = new_uuid()
        b.if_start(
            g_fl_exists,
            100,
            out_ref(u_fl, tmp_var),
            wiring_comment=f"- Input checks whether {field_key} key exists in Payload",
        )
        b.set_text_var(tmp_var, [("out", (u_fl, tmp_var))])
        u_fl_true_m = b.match_text([("var", tmp_var)], r"^(?:1|true|yes|是|真)$", case_sensitive=False)
        u_fl_true_cnt = b.count_items(out_ref(u_fl_true_m, "Matches"))
        g_fl_true = new_uuid()
        b.if_start(
            g_fl_true,
            2,
            out_ref(u_fl_true_cnt, "Count"),
            num_val="0",
            wiring_comment=f"- Input checks {tmp_var} match count > 0 for true/1/是/Yes",
        )
        b.set_text_var(flag_var, [("lit", "1")])
        b.if_else(g_fl_true)
        u_fl_false_m = b.match_text([("var", tmp_var)], r"^(?:0|false|no|否|假)$", case_sensitive=False)
        u_fl_false_cnt = b.count_items(out_ref(u_fl_false_m, "Matches"))
        g_fl_false = new_uuid()
        b.if_start(
            g_fl_false,
            2,
            out_ref(u_fl_false_cnt, "Count"),
            num_val="0",
            wiring_comment=f"- Input checks {tmp_var} match count > 0 for false/0/否/No",
        )
        b.set_text_var(flag_var, [("lit", "0")])
        b.if_else(g_fl_false)
        raw_bool_pat = rf'"{field_key}"\s*:\s*(?:true|"true"|1|"1")(?=[\s,}}])'
        u_raw_fl_m = b.match_text([("var", "Raw Input")], raw_bool_pat, case_sensitive=False)
        u_raw_fl_cnt = b.count_items(out_ref(u_raw_fl_m, "Matches"))
        g_raw_fl = new_uuid()
        b.if_start(
            g_raw_fl,
            2,
            out_ref(u_raw_fl_cnt, "Count"),
            num_val="0",
            wiring_comment=f"- Input checks Raw Input fallback match count > 0 for {field_key}",
        )
        b.set_text_var(flag_var, [("lit", "1")])
        b.if_else(g_raw_fl)
        b.set_text_var(flag_var, [("lit", "0")])
        b.if_end(g_raw_fl)
        b.if_end(g_fl_false)
        b.if_end(g_fl_true)
        b.if_end(g_fl_exists)

    u_records = b.get_dict_val(out_ref(u_payload, "Payload"), [("lit", "records")], custom_name="Records List")
    u_rec_cnt = b.count_items(out_ref(u_records, "Records List"))
    b.set_var("Records Count", out_ref(u_rec_cnt, "Count"))

    g_rec_min = new_uuid()
    b.if_start(
        g_rec_min,
        0,
        var_ref("Records Count"),
        num_val="1",
        wiring_comment="- Input checks Records Count < 1",
    )
    b.fail_and_exit("没有可记录的餐食", [("lit", "records 数组为空或缺失，至少需要 1 条记录。")])
    b.if_end(g_rec_min)

    g_rec_max = new_uuid()
    b.if_start(
        g_rec_max,
        2,
        var_ref("Records Count"),
        num_val="50",
        wiring_comment="- Input checks Records Count > 50",
    )
    b.fail_and_exit("单批记录数量过多", [("lit", "单次最多 50 条，当前共 "), ("var", "Records Count"), ("lit", " 条。")])
    b.if_end(g_rec_max)

    # ------------------------------------------------------------------
    # Stage 3: 6-Field Validation, Local Time Resolution, v2 Fingerprint & Pre-check
    # ------------------------------------------------------------------
    b.comment("--- 阶段三：6 项必填校验、本地日期时间解析、v2 规范指纹与旧版账本兼容预检 ---")
    u_req_list = b.static_list(REQUIRED_FIELD_KEYS)
    u_macro_list = b.static_list([k for k, _ in MACRO_LIMITS])
    u_state_list = b.static_list(STATE_KEYS)
    u_limits_dict = b.build_dict([dict_text_item(k, [("lit", lim)]) for k, lim in MACRO_LIMITS])

    u_zero = b.number("0")
    for cname in (
        "Total Calories",
        "Total Protein",
        "Total Carbs",
        "Total Fat",
        "Pending Write Count",
        "Preview Skip Count",
        "Preview Conflict Count",
        "Preview Recover Count",
        "Brief Added Count",
    ):
        b.set_var(cname, out_ref(u_zero, "Number"))
    b.set_text_var("First Date Display", [("lit", "UNSET")])
    b.set_text_var("Multi Date Flag", [("lit", "0")])
    b.set_text_var("Brief Lines", [("lit", "NONE")])
    b.set_text_var("Detail Lines", [("lit", "--- 各餐完整明细 ---\n")])
    u_seen_init = b.build_dict([])
    b.set_var("Seen IDs Map", out_ref(u_seen_init, "Dictionary"))

    g_val_loop = new_uuid()
    b.repeat_each_start(
        g_val_loop,
        out_ref(u_records, "Records List"),
        wiring_comment="- Input iterates over Records List\n- Saves Current Record and Current Index before inner loops",
    )
    b.set_var("Current Record", var_ref("Repeat Item"))
    b.set_var("Current Index", var_ref("Repeat Index"))

    # 3.1 Shared loop: all 6 required fields must exist and be non-empty
    g_req_loop = new_uuid()
    b.repeat_each_start(
        g_req_loop,
        out_ref(u_req_list, "List"),
        wiring_comment="- Input iterates over 6 required fields via Repeat Item 2",
    )
    u_fval = b.get_dict_val(var_ref("Current Record"), [("var", "Repeat Item 2")], custom_name="Field Value")
    u_ftext = b.text([("out", (u_fval, "Field Value"))])
    g_fchk = new_uuid()
    b.if_start(
        g_fchk,
        101,
        out_ref(u_ftext, "Text"),
        wiring_comment="- Input checks extracted Field Value text is non-empty",
    )
    b.fail_and_exit(
        "记录缺少必要字段",
        [
            ("lit", "第 "),
            ("var", "Current Index"),
            ("lit", " 条记录缺少必要字段「"),
            ("var", "Repeat Item 2"),
            ("lit", "」，已中止导入（不会自动转为 0）。"),
        ],
    )
    b.if_end(g_fchk)
    b.repeat_each_end(g_req_loop)

    # 3.2 Shared loop: numeric format, upper bound & non-zero sum check
    b.set_var("Record Macro Sum", out_ref(u_zero, "Number"))
    g_num_loop = new_uuid()
    b.repeat_each_start(
        g_num_loop,
        out_ref(u_macro_list, "List"),
        wiring_comment="- Input iterates over the 4 nutrient keys via Repeat Item 2",
    )
    u_mval = b.get_dict_val(var_ref("Current Record"), [("var", "Repeat Item 2")], custom_name="Macro Value")
    b.set_text_var("Macro Text", [("out", (u_mval, "Macro Value"))])
    u_m_match = b.match_text([("var", "Macro Text")], NON_NEG_NUMBER_REGEX)
    u_m_cnt = b.count_items(out_ref(u_m_match, "Matches"))
    g_mfmt = new_uuid()
    b.if_start(
        g_mfmt,
        0,
        out_ref(u_m_cnt, "Count"),
        num_val="1",
        wiring_comment="- Input checks Match Text count for non-negative finite number",
    )
    b.fail_and_exit(
        "营养数值格式错误",
        [
            ("lit", "第 "),
            ("var", "Current Index"),
            ("lit", " 条记录的「"),
            ("var", "Repeat Item 2"),
            ("lit", "」数值（"),
            ("var", "Macro Text"),
            ("lit", "）不是合法非负数字。"),
        ],
    )
    b.if_end(g_mfmt)

    u_lim = b.get_dict_val(out_ref(u_limits_dict, "Dictionary"), [("var", "Repeat Item 2")], custom_name="Macro Limit")
    u_diff = b.math_op(out_ref(u_lim, "Macro Limit"), var_ref("Macro Text"), op="-")
    g_mmax = new_uuid()
    b.if_start(
        g_mmax,
        0,
        out_ref(u_diff, "Calculation Result"),
        num_val="0",
        wiring_comment="- Input checks Limit minus Macro Text < 0 to reject abnormal values",
    )
    b.fail_and_exit(
        "营养数值异常过大",
        [
            ("lit", "第 "),
            ("var", "Current Index"),
            ("lit", " 条记录的「"),
            ("var", "Repeat Item 2"),
            ("lit", "」数值（"),
            ("var", "Macro Text"),
            ("lit", "）超过上限 "),
            ("out", (u_lim, "Macro Limit")),
            ("lit", "。"),
        ],
    )
    b.if_end(g_mmax)

    b.add_to_number_var("Record Macro Sum", var_ref("Macro Text"))
    b.repeat_each_end(g_num_loop)

    g_zero_sum = new_uuid()
    b.if_start(
        g_zero_sum,
        1,
        var_ref("Record Macro Sum"),
        num_val="0",
        wiring_comment="- Input checks Record Macro Sum <= 0 to reject all-zero records",
    )
    b.fail_and_exit("无效的全零营养记录", [("lit", "第 "), ("var", "Current Index"), ("lit", " 条记录四项营养全为 0，已拒绝。")])
    b.if_end(g_zero_sum)

    # 3.3 Record ID safety & in-batch uniqueness
    u_rid = b.get_dict_val(var_ref("Current Record"), [("lit", "id")], custom_name="Record ID")
    b.set_text_var("Record ID", [("out", (u_rid, "Record ID"))])
    u_id_match = b.match_text([("var", "Record ID")], SAFE_ID_REGEX)
    u_id_cnt = b.count_items(out_ref(u_id_match, "Matches"))
    g_id_fmt = new_uuid()
    b.if_start(
        g_id_fmt,
        0,
        out_ref(u_id_cnt, "Count"),
        num_val="1",
        wiring_comment="- Input checks Match Text count for safe Record ID syntax",
    )
    b.fail_and_exit(
        "记录 ID 格式不合法",
        [("lit", "第 "), ("var", "Current Index"), ("lit", " 条 id「"), ("var", "Record ID"), ("lit", "」格式不合法。")],
    )
    b.if_end(g_id_fmt)

    g_id_dots = new_uuid()
    b.if_start(
        g_id_dots,
        99,
        var_ref("Record ID"),
        str_val="..",
        wiring_comment="- Input checks Record ID does not contain '..'",
    )
    b.fail_and_exit("记录 ID 不安全", [("lit", "记录 id 不允许包含「..」："), ("var", "Record ID")])
    b.if_end(g_id_dots)

    u_seen_hit = b.get_dict_val(var_ref("Seen IDs Map"), [("var", "Record ID")], custom_name="Seen Hit")
    g_dup_id = new_uuid()
    b.if_start(
        g_dup_id,
        100,
        out_ref(u_seen_hit, "Seen Hit"),
        wiring_comment="- Input checks Seen Hit for duplicate id in batch",
    )
    b.fail_and_exit("批次内存在重复 ID", [("lit", "记录 id「"), ("var", "Record ID"), ("lit", "」重复，已拒绝。")])
    b.if_end(g_dup_id)
    u_seen_upd = b.set_dict_val(var_ref("Seen IDs Map"), [("var", "Record ID")], [("lit", "1")])
    b.set_var("Seen IDs Map", out_ref(u_seen_upd, "Dictionary"))

    # 3.4 Normalize nutrients & build optional display label (`meal`/`food` optional)
    u_dt_raw = b.get_dict_val(var_ref("Current Record"), [("lit", "datetime")], custom_name="Record Datetime")
    b.set_text_var("Record Datetime", [("out", (u_dt_raw, "Record Datetime"))])

    for jkey, _, _, _, _, norm_var in NUTRIENT_SPECS:
        u_raw_n = b.get_dict_val(var_ref("Current Record"), [("lit", jkey)], custom_name=f"Raw {jkey}")
        u_coerced_n = b.coerce_number(out_ref(u_raw_n, f"Raw {jkey}"))
        b.set_var(norm_var, out_ref(u_coerced_n, "Calculation Result"))

    u_meal = b.get_dict_val(var_ref("Current Record"), [("lit", "meal")], custom_name="Record Meal")
    u_food = b.get_dict_val(var_ref("Current Record"), [("lit", "food")], custom_name="Record Food")
    g_has_meal = new_uuid()
    b.if_start(
        g_has_meal,
        100,
        out_ref(u_meal, "Record Meal"),
        wiring_comment="- Input checks whether optional meal display field is present",
    )
    g_has_food_a = new_uuid()
    b.if_start(
        g_has_food_a,
        100,
        out_ref(u_food, "Record Food"),
        wiring_comment="- Input checks whether optional food display field is also present",
    )
    b.set_text_var("Record Label", [("out", (u_meal, "Record Meal")), ("lit", " - "), ("out", (u_food, "Record Food"))])
    b.if_else(g_has_food_a)
    b.set_text_var("Record Label", [("out", (u_meal, "Record Meal"))])
    b.if_end(g_has_food_a)
    b.if_else(g_has_meal)
    g_has_food_b = new_uuid()
    b.if_start(
        g_has_food_b,
        100,
        out_ref(u_food, "Record Food"),
        wiring_comment="- Input checks whether optional food field is present when meal is omitted",
    )
    b.set_text_var("Record Label", [("out", (u_food, "Record Food"))])
    b.if_else(g_has_food_b)
    b.set_text_var("Record Label", [("var", "Record ID")])
    b.if_end(g_has_food_b)
    b.if_end(g_has_meal)

    # Compact meal label (<= 8 chars from optional meal, else "第N餐") for main confirm UI
    g_brief_meal = new_uuid()
    b.if_start(
        g_brief_meal,
        100,
        out_ref(u_meal, "Record Meal"),
        wiring_comment="- Input checks whether optional meal exists to build short confirmation label",
    )
    u_brief_m = b.match_text([("out", (u_meal, "Record Meal"))], r"(?s)^.{1,8}")
    u_brief_1 = new_uuid()
    b.add(
        "is.workflow.actions.getitemfromlist",
        {
            "UUID": u_brief_1,
            "WFInput": out_ref(u_brief_m, "Matches"),
            "WFItemSpecifier": "First Item",
        },
    )
    b.set_text_var("Brief Name", [("out", (u_brief_1, "Item from List"))])
    b.if_else(g_brief_meal)
    b.set_text_var("Brief Name", [("lit", "第"), ("var", "Current Index"), ("lit", "餐")])
    b.if_end(g_brief_meal)

    # 3.5 Pre-read local ledger and validate the snapshot before classifying the record.
    u_pre_file = b.open_ledger_file([("var", "Record ID")])
    b.inspect_ledger(u_pre_file, tok_var("Record ID"))
    b.set_text_var("Pre Ledger State", [("lit", "none")])
    g_pre_file = new_uuid()
    b.if_start(
        g_pre_file, 100, out_ref(u_pre_file, "File"),
        wiring_comment="- Input checks whether the local ledger File exists",
    )
    g_pre_valid = new_uuid()
    b.if_start(
        g_pre_valid, 5, var_ref("Ledger Snapshot"), str_val=INVALID_LEDGER_SNAPSHOT,
        wiring_comment="- Input checks the existing ledger has a valid snapshot",
    )
    b.set_text_var("Pre Ledger State", [("lit", "valid")])
    b.if_else(g_pre_valid)
    b.set_text_var("Pre Ledger State", [("lit", "corrupt")])
    b.if_end(g_pre_valid)
    b.if_end(g_pre_file)

    # 3.6 Resolve datetime (full ISO preserved; date-only reuses same-day stored time OR combines target date + Run Local Time)
    u_dt_full = b.match_text([("var", "Record Datetime")], ISO_DATETIME_TZ_REGEX)
    u_dt_full_cnt = b.count_items(out_ref(u_dt_full, "Matches"))
    g_dt_full = new_uuid()
    b.if_start(
        g_dt_full,
        2,
        out_ref(u_dt_full_cnt, "Count"),
        num_val="0",
        wiring_comment="- Input checks Match Text count for full ISO 8601 datetime with timezone",
    )
    b.set_text_var("Resolved Datetime", [("var", "Record Datetime")])
    u_full_ymd_m = b.match_text([("var", "Record Datetime")], r"^\d{4}-\d{2}-\d{2}")
    u_full_ymd_1 = new_uuid()
    b.add(
        "is.workflow.actions.getitemfromlist",
        {
            "UUID": u_full_ymd_1,
            "WFInput": out_ref(u_full_ymd_m, "Matches"),
            "WFItemSpecifier": "First Item",
        },
    )
    b.set_text_var("Record Date Display", [("out", (u_full_ymd_1, "Item from List"))])
    b.set_text_var("Date Mode Note", [("lit", "（指定时间）")])
    u_parsed_full = b.specified_date([("var", "Resolved Datetime")])
    g_pfull = new_uuid()
    b.if_start(
        g_pfull,
        101,
        out_ref(u_parsed_full, "Date"),
        wiring_comment="- Input checks Date output parsed validly from full ISO timestamp",
    )
    b.fail_and_exit("日期时间无法识别", [("lit", "系统无法解析「"), ("var", "Resolved Datetime"), ("lit", "」。")])
    b.if_end(g_pfull)
    b.verify_full_iso_date("Resolved Datetime", u_parsed_full)
    b.set_var("Parsed Record Date", out_ref(u_parsed_full, "Date"))
    b.set_text_var("Record Date Mode", [("lit", "full_iso")])
    b.set_text_var("Record Expected YMD", [("lit", "NONE")])

    b.if_else(g_dt_full)
    u_dt_date = b.match_text([("var", "Record Datetime")], ISO_DATE_ONLY_REGEX)
    u_dt_date_cnt = b.count_items(out_ref(u_dt_date, "Matches"))
    g_dt_date = new_uuid()
    b.if_start(
        g_dt_date,
        2,
        out_ref(u_dt_date_cnt, "Count"),
        num_val="0",
        wiring_comment="- Input checks Match Text count for YYYY-MM-DD date-only string",
    )
    b.set_text_var("Record Date Display", [("var", "Record Datetime")])
    b.set_text_var("Should Resolve Local", [("lit", "1")])

    g_reuse_dt = new_uuid()
    b.if_start(
        g_reuse_dt,
        4,
        var_ref("Pre Ledger State"),
        str_val="valid",
        wiring_comment="- Input checks Pre Ledger State == valid to reuse same-day stored timestamp",
    )
    u_stored_d_m = b.match_text([("var", "Ledger Datetime")], r"^\d{4}-\d{2}-\d{2}")
    u_stored_d_1 = new_uuid()
    b.add(
        "is.workflow.actions.getitemfromlist",
        {
            "UUID": u_stored_d_1,
            "WFInput": out_ref(u_stored_d_m, "Matches"),
            "WFItemSpecifier": "First Item",
        },
    )
    u_stored_dp = b.text([("out", (u_stored_d_1, "Item from List"))])
    g_same_day = new_uuid()
    b.if_start(
        g_same_day,
        4,
        out_ref(u_stored_dp, "Text"),
        str_val=tok_var("Record Datetime"),
        wiring_comment="- Input checks Stored Date Prefix equals incoming YYYY-MM-DD",
    )
    b.set_text_var("Resolved Datetime", [("var", "Ledger Datetime")])
    u_parsed_re = b.specified_date([("var", "Resolved Datetime")])
    g_pre_dt_ok = new_uuid()
    b.if_start(
        g_pre_dt_ok,
        101,
        out_ref(u_parsed_re, "Date"),
        wiring_comment="- Input checks Date output parsed validly from reused Ledger Datetime",
    )
    b.fail_and_exit("已存日期无法识别", [("lit", "账本中的时间无法解析："), ("var", "Resolved Datetime")])
    b.if_end(g_pre_dt_ok)
    u_re_ymd = b.format_date_custom(tok_out(u_parsed_re, "Date"), "yyyy-MM-dd")
    u_re_ymd_t = b.text([("out", (u_re_ymd, "Formatted Date"))])
    g_re_ymd_guard = new_uuid()
    b.if_start(
        g_re_ymd_guard,
        5,
        out_ref(u_re_ymd_t, "Text"),
        str_val=tok_var("Record Datetime"),
        wiring_comment="- Input verifies reused Ledger Datetime resolves to the target YYYY-MM-DD",
    )
    b.fail_and_exit(
        "已存日期不一致",
        [("lit", "账本中的时间「"), ("var", "Resolved Datetime"), ("lit", "」与目标日期「"), ("var", "Record Datetime"), ("lit", "」不一致，已安全中止。")],
    )
    b.if_end(g_re_ymd_guard)
    b.set_var("Parsed Record Date", out_ref(u_parsed_re, "Date"))
    b.set_text_var("Record Date Mode", [("lit", "reuse_ledger")])
    b.set_text_var("Record Expected YMD", [("var", "Record Datetime")])
    b.set_text_var("Date Mode Note", [("lit", "（复用已存记录时间）")])
    b.set_text_var("Should Resolve Local", [("lit", "0")])
    b.if_end(g_same_day)
    b.if_end(g_reuse_dt)

    g_do_local = new_uuid()
    b.if_start(
        g_do_local,
        4,
        var_ref("Should Resolve Local"),
        str_val="1",
        wiring_comment="- Input checks Should Resolve Local == 1 to pair YYYY-MM-DD with Run Local Time",
    )
    u_local_dt = b.specified_date([("var", "Record Datetime"), ("lit", " "), ("var", "Run Local Time")])
    g_local_dt_ok = new_uuid()
    b.if_start(
        g_local_dt_ok,
        101,
        out_ref(u_local_dt, "Date"),
        wiring_comment="- Input checks Date output parsed from combined YYYY-MM-DD and Run Local Time",
    )
    b.fail_and_exit("日期时间无法识别", [("lit", "系统无法解析日期「"), ("var", "Record Datetime"), ("lit", "」。")])
    b.if_end(g_local_dt_ok)

    u_chk_ymd = b.format_date_custom(tok_out(u_local_dt, "Date"), "yyyy-MM-dd")
    u_chk_ymd_t = b.text([("out", (u_chk_ymd, "Formatted Date"))])
    g_ymd_guard = new_uuid()
    b.if_start(
        g_ymd_guard,
        5,
        out_ref(u_chk_ymd_t, "Text"),
        str_val=tok_var("Record Datetime"),
        wiring_comment="- Input verifies parsed calendar date matches Record Datetime to prevent date drift or invalid calendar dates",
    )
    b.fail_and_exit(
        "日期不合法",
        [("lit", "第 "), ("var", "Current Index"), ("lit", " 条日期「"), ("var", "Record Datetime"), ("lit", "」不是有效公历日期。")],
    )
    b.if_end(g_ymd_guard)

    u_iso_local = b.format_date_custom(tok_out(u_local_dt, "Date"), "yyyy-MM-dd'T'HH:mm:ssXXXXX")
    b.set_text_var("Resolved Datetime", [("out", (u_iso_local, "Formatted Date"))])
    b.set_var("Parsed Record Date", out_ref(u_local_dt, "Date"))
    b.set_text_var("Record Date Mode", [("lit", "date_only")])
    b.set_text_var("Record Expected YMD", [("var", "Record Datetime")])
    b.set_text_var("Date Mode Note", [("lit", "（仅日期自动补全本地时间，非实际进餐时间）")])
    b.if_end(g_do_local)

    b.if_else(g_dt_date)
    b.fail_and_exit(
        "日期或时区格式非法",
        [("lit", "第 "), ("var", "Current Index"), ("lit", " 条 datetime「"), ("var", "Record Datetime"), ("lit", "」不合法。")],
    )
    b.if_end(g_dt_date)
    b.if_end(g_dt_full)

    # Track distinct dates across the batch for the compact header
    g_first_dt = new_uuid()
    b.if_start(
        g_first_dt,
        4,
        var_ref("First Date Display"),
        str_val="UNSET",
        wiring_comment="- Input checks First Date Display == UNSET to capture initial batch date",
    )
    b.set_text_var("First Date Display", [("var", "Record Date Display")])
    b.if_else(g_first_dt)
    g_diff_dt = new_uuid()
    b.if_start(
        g_diff_dt,
        5,
        var_ref("Record Date Display"),
        str_val=tok_var("First Date Display"),
        wiring_comment="- Input checks Record Date Display != First Date Display for multi-day batches",
    )
    b.set_text_var("Multi Date Flag", [("lit", "1")])
    b.if_end(g_diff_dt)
    b.if_end(g_first_dt)

    # 3.7 Canonical v2 fingerprint & classification (`Record Action` & `Short Action`)
    u_rec_epoch = b.seconds_between(tok_var("Parsed Record Date"), tok_var("Epoch Origin"))
    u_fp = b.text(
        [
            ("lit", "v2|"),
            ("out", (u_rec_epoch, "Time Between Dates")),
            ("lit", "|"),
            ("var", "Norm Calories"),
            ("lit", "|"),
            ("var", "Norm Protein"),
            ("lit", "|"),
            ("var", "Norm Carbs"),
            ("lit", "|"),
            ("var", "Norm Fat"),
        ]
    )

    g_cls = new_uuid()
    b.if_start(
        g_cls,
        4,
        var_ref("Pre Ledger State"),
        str_val="corrupt",
        wiring_comment="- Input checks Pre Ledger State == corrupt",
    )
    b.set_text_var("Record Action", [("lit", "账本损坏阻止")])
    b.set_text_var("Short Action", [("lit", "损坏")])
    b.add_to_number_var("Preview Conflict Count", "1")
    b.if_else(g_cls)
    g_cls_val = new_uuid()
    b.if_start(
        g_cls_val,
        4,
        var_ref("Pre Ledger State"),
        str_val="valid",
        wiring_comment="- Input checks Pre Ledger State == valid for canonical v2 fingerprint comparison",
    )
    g_fp_cmp = new_uuid()
    b.if_start(
        g_fp_cmp,
        5,
        var_ref("Ledger Canonical FP"),
        str_val=tok_out(u_fp, "Text"),
        wiring_comment="- Input compares Ledger Canonical FP against v2 fingerprint",
    )
    b.set_text_var("Record Action", [("lit", "冲突阻止")])
    b.set_text_var("Short Action", [("lit", "冲突")])
    b.add_to_number_var("Preview Conflict Count", "1")
    b.if_else(g_fp_cmp)
    g_st_cmp = new_uuid()
    b.if_start(
        g_st_cmp,
        4,
        var_ref("Ledger Status"),
        str_val="completed",
        wiring_comment="- Input checks Ledger Status == completed",
    )
    b.set_text_var("Record Action", [("lit", "已写跳过")])
    b.set_text_var("Short Action", [("lit", "跳过")])
    b.add_to_number_var("Preview Skip Count", "1")
    b.if_else(g_st_cmp)
    b.set_text_var("Record Action", [("lit", "中断待核查")])
    b.set_text_var("Short Action", [("lit", "核查")])
    b.add_to_number_var("Preview Recover Count", "1")
    b.if_end(g_st_cmp)
    b.if_end(g_fp_cmp)
    b.if_else(g_cls_val)
    b.set_text_var("Record Action", [("lit", "待写入")])
    b.set_text_var("Short Action", [("lit", "待写")])
    b.add_to_number_var("Pending Write Count", "1")
    b.add_to_number_var("Total Calories", var_ref("Norm Calories"))
    b.add_to_number_var("Total Protein", var_ref("Norm Protein"))
    b.add_to_number_var("Total Carbs", var_ref("Norm Carbs"))
    b.add_to_number_var("Total Fat", var_ref("Norm Fat"))
    b.if_end(g_cls_val)
    b.if_end(g_cls)

    # Compact brief lines (capped at 3 rows; no IDs, no full timestamps)
    g_brief_cap = new_uuid()
    b.if_start(
        g_brief_cap,
        0,
        var_ref("Brief Added Count"),
        num_val="3",
        wiring_comment="- Input checks Brief Added Count < 3 to keep main confirmation menu compact",
    )
    u_brief_row = b.text(
        [
            ("var", "Current Index"),
            ("lit", ". ["),
            ("var", "Short Action"),
            ("lit", "] "),
            ("var", "Brief Name"),
            ("lit", " "),
            ("var", "Norm Calories"),
            ("lit", "kcal"),
        ]
    )
    g_brief_first = new_uuid()
    b.if_start(
        g_brief_first,
        0,
        var_ref("Brief Added Count"),
        num_val="1",
        wiring_comment="- Input checks Brief Added Count < 1 to write first Brief Lines row cleanly",
    )
    b.set_text_var("Brief Lines", [("out", (u_brief_row, "Text"))])
    b.if_else(g_brief_first)
    b.set_text_var(
        "Brief Lines",
        [("var", "Brief Lines"), ("lit", "\n"), ("out", (u_brief_row, "Text"))],
    )
    b.if_end(g_brief_first)
    b.add_to_number_var("Brief Added Count", "1")
    b.if_end(g_brief_cap)

    # Full detail lines (shown only via scrollable Show Result when user selects「查看明细」)
    b.set_text_var(
        "Detail Lines",
        [
            ("var", "Detail Lines"),
            ("var", "Current Index"),
            ("lit", ". ["),
            ("var", "Record Action"),
            ("lit", "] "),
            ("var", "Record Label"),
            ("lit", " (ID: "),
            ("var", "Record ID"),
            ("lit", ")\n   日期: "),
            ("var", "Record Date Display"),
            ("lit", " | 时间: "),
            ("var", "Resolved Datetime"),
            ("var", "Date Mode Note"),
            ("lit", "\n   "),
            ("var", "Norm Calories"),
            ("lit", " kcal | 蛋白 "),
            ("var", "Norm Protein"),
            ("lit", " g | 碳水 "),
            ("var", "Norm Carbs"),
            ("lit", " g | 脂肪 "),
            ("var", "Norm Fat"),
            ("lit", " g\n"),
        ],
    )

    u_norm_dict = b.build_dict(
        [
            dict_text_item("id", [("var", "Record ID")]),
            dict_text_item("datetime", [("var", "Resolved Datetime")]),
            dict_text_item("date_display", [("var", "Record Date Display")]),
            dict_text_item("label", [("var", "Record Label")]),
            dict_text_item("brief_name", [("var", "Brief Name")]),
            dict_text_item("calories", [("var", "Norm Calories")]),
            dict_text_item("protein", [("var", "Norm Protein")]),
            dict_text_item("carbs", [("var", "Norm Carbs")]),
            dict_text_item("fat", [("var", "Norm Fat")]),
            dict_text_item("fingerprint", [("out", (u_fp, "Text"))]),
            dict_text_item("action", [("var", "Record Action")]),
            dict_text_item("date_mode", [("var", "Record Date Mode")]),
            dict_text_item("expected_ymd", [("var", "Record Expected YMD")]),
            dict_text_item("expected_epoch", [("out", (u_rec_epoch, "Time Between Dates"))]),
            dict_text_item("ledger_snapshot", [("var", "Ledger Snapshot")]),
        ]
    )
    b.append_var("Normalized Records", out_ref(u_norm_dict, "Dictionary"))
    b.append_var("Normalized Dates", var_ref("Parsed Record Date"))
    b.repeat_each_end(g_val_loop)

    # ------------------------------------------------------------------
    # Stage 4: Fast-Exit, Compact Confirmation Menu &「查看明细」Flow
    # ------------------------------------------------------------------
    b.comment("--- 阶段四：紧凑确认主界面、查看明细、重复快速退出与预览测试 ---")
    g_sum_dt = new_uuid()
    b.if_start(
        g_sum_dt,
        4,
        var_ref("Multi Date Flag"),
        str_val="1",
        wiring_comment="- Input checks Multi Date Flag == 1 to summarize multi-day batch date",
    )
    b.set_text_var("Summary Date", [("var", "First Date Display"), ("lit", " 等多日")])
    b.if_else(g_sum_dt)
    b.set_text_var("Summary Date", [("var", "First Date Display")])
    b.if_end(g_sum_dt)

    g_more_brief = new_uuid()
    b.if_start(
        g_more_brief,
        2,
        var_ref("Records Count"),
        num_val="3",
        wiring_comment="- Input checks Records Count > 3 to append overflow hint to Brief Lines",
    )
    u_more_cnt = b.math_op(var_ref("Records Count"), "3", op="-")
    b.set_text_var(
        "Brief Lines",
        [
            ("var", "Brief Lines"),
            ("lit", "\n…另有 "),
            ("out", (u_more_cnt, "Calculation Result")),
            ("lit", " 条，请点「查看明细」"),
        ],
    )
    b.if_end(g_more_brief)

    u_compact_hdr = b.text(
        [
            ("lit", "日期 "),
            ("var", "Summary Date"),
            ("lit", "｜共"),
            ("var", "Records Count"),
            ("lit", "条（待写"),
            ("var", "Pending Write Count"),
            ("lit", " 跳过"),
            ("var", "Preview Skip Count"),
            ("lit", " 冲突"),
            ("var", "Preview Conflict Count"),
            ("lit", " 待核"),
            ("var", "Preview Recover Count"),
            ("lit", "）\n预计新增 "),
            ("var", "Total Calories"),
            ("lit", " kcal｜蛋"),
            ("var", "Total Protein"),
            ("lit", " 碳"),
            ("var", "Total Carbs"),
            ("lit", " 脂"),
            ("var", "Total Fat"),
            ("lit", " g（健康为累计统计）"),
        ]
    )
    u_compact_body = b.text(
        [
            ("out", (u_compact_hdr, "Text")),
            ("lit", "\n"),
            ("var", "Brief Lines"),
        ]
    )
    u_full_detail_body = b.text(
        [
            ("out", (u_compact_hdr, "Text")),
            ("lit", "\n（提示：Apple 健康营养为累计统计，请勿与手动录入重复）\n\n"),
            ("var", "Detail Lines"),
        ]
    )

    g_fast_exit = new_uuid()
    b.if_multi_start(
        g_fast_exit,
        1,
        [
            {"WFCondition": 0, "WFNumberValue": "1", "WFInput": cond_input(var_ref("Pending Write Count"))},
            {"WFCondition": 0, "WFNumberValue": "1", "WFInput": cond_input(var_ref("Preview Recover Count"))},
        ],
        wiring_comment="- Input checks Pending Write Count < 1 and Preview Recover Count < 1 for fast exit",
    )
    b.render_reports(
        [("out", (u_compact_body, "Text"))],
        [("out", (u_full_detail_body, "Text"))],
    )
    g_fast_big = new_uuid()
    b.if_start(
        g_fast_big,
        2,
        var_ref("Records Count"),
        num_val="3",
        wiring_comment="- Input checks Records Count > 3 to avoid text overflow in fast-exit alert",
    )
    g_fast_menu = new_uuid()
    b.menu_start(
        g_fast_menu,
        [("lit", "无需写入（已跳过或阻止）\n"), ("var", "Report Summary")],
        ["完成", "查看明细"],
        wiring_comment="- Menu prompt displays compact fast-exit summary with optional detail sheet",
    )
    b.menu_case(g_fast_menu, "完成")
    b.exit_shortcut()
    b.menu_case(g_fast_menu, "查看明细")
    b.show_result([("var", "Report Details")])
    b.exit_shortcut()
    b.menu_end(g_fast_menu)
    b.if_else(g_fast_big)
    b.fail_and_exit(
        "无需写入（已跳过或阻止）",
        [("var", "Report Summary")],
    )
    b.if_end(g_fast_big)
    b.if_end(g_fast_exit)

    b.set_var("Confirm Summary", out_ref(u_compact_body, "Text"))
    g_all_new = new_uuid()
    b.if_multi_start(
        g_all_new,
        1,
        [
            {"WFCondition": 0, "WFNumberValue": "1", "WFInput": cond_input(var_ref(name))}
            for name in ("Preview Skip Count", "Preview Conflict Count", "Preview Recover Count")
        ],
        wiring_comment="- Input checks skipped, conflict, and recovery counts are zero for the shorter confirmation",
    )
    b.set_text_var(
        "Confirm Summary",
        [
            ("var", "Summary Date"),
            ("lit", " · "),
            ("var", "Pending Write Count"),
            ("lit", " 餐\n预计新增 "),
            ("var", "Total Calories"),
            ("lit", " kcal\n蛋白质 "),
            ("var", "Total Protein"),
            ("lit", " g · 碳水 "),
            ("var", "Total Carbs"),
            ("lit", " g · 脂肪 "),
            ("var", "Total Fat"),
            ("lit", " g"),
        ],
    )
    b.if_end(g_all_new)

    b.set_text_var("Need Detail", [("lit", "0")])
    b.set_text_var("User Choice", [("lit", "cancel")])

    g_mode_gate = new_uuid()
    b.if_start(
        g_mode_gate,
        4,
        var_ref("Is Dry Run"),
        str_val="1",
        wiring_comment="- Input checks Is Dry Run to show compact dry-run confirmation menu",
    )
    g_dry_menu = new_uuid()
    b.menu_start(
        g_dry_menu,
        [("lit", "预览（不写入）\n"), ("out", (u_compact_body, "Text"))],
        ["查看明细", "完成预览", "取消"],
        wiring_comment="- Menu prompt displays compact dry-run confirmation summary",
    )
    b.menu_case(g_dry_menu, "查看明细")
    b.set_text_var("Need Detail", [("lit", "1")])
    b.menu_case(g_dry_menu, "完成预览")
    b.set_text_var("User Choice", [("lit", "preview")])
    b.menu_case(g_dry_menu, "取消")
    b.exit_shortcut()
    b.menu_end(g_dry_menu)

    b.if_else(g_mode_gate)
    g_prod_menu = new_uuid()
    b.menu_start(
        g_prod_menu,
        [("var", "Confirm Summary")],
        ["确认写入 Apple 健康", "查看明细", "取消"],
        wiring_comment="- Menu prompt displays compact write confirmation summary",
    )
    b.menu_case(g_prod_menu, "确认写入 Apple 健康")
    b.set_text_var("User Choice", [("lit", "write")])
    b.menu_case(g_prod_menu, "查看明细")
    b.set_text_var("Need Detail", [("lit", "1")])
    b.menu_case(g_prod_menu, "取消")
    b.exit_shortcut()
    b.menu_end(g_prod_menu)
    b.if_end(g_mode_gate)

    # Independent scrollable detail viewer when user selects「查看明细」
    g_show_det = new_uuid()
    b.if_start(
        g_show_det,
        4,
        var_ref("Need Detail"),
        str_val="1",
        wiring_comment="- Input checks Need Detail == 1 to show scrollable full details then follow-up action menu",
    )
    b.show_result([("out", (u_full_detail_body, "Text"))])
    g_det_gate = new_uuid()
    b.if_start(
        g_det_gate,
        4,
        var_ref("Is Dry Run"),
        str_val="1",
        wiring_comment="- Input checks Is Dry Run for post-detail confirmation menu",
    )
    g_dry_after = new_uuid()
    b.menu_start(
        g_dry_after,
        [("lit", "【预览·已查看明细】\n"), ("out", (u_compact_hdr, "Text"))],
        ["完成预览", "取消"],
        wiring_comment="- Menu prompt lets user complete preview or cancel after inspecting details",
    )
    b.menu_case(g_dry_after, "完成预览")
    b.set_text_var("User Choice", [("lit", "preview")])
    b.menu_case(g_dry_after, "取消")
    b.exit_shortcut()
    b.menu_end(g_dry_after)
    b.if_else(g_det_gate)
    g_prod_after = new_uuid()
    b.menu_start(
        g_prod_after,
        [("var", "Confirm Summary")],
        ["确认写入 Apple 健康", "取消"],
        wiring_comment="- Menu prompt lets user confirm write or cancel after inspecting details",
    )
    b.menu_case(g_prod_after, "确认写入 Apple 健康")
    b.set_text_var("User Choice", [("lit", "write")])
    b.menu_case(g_prod_after, "取消")
    b.exit_shortcut()
    b.menu_end(g_prod_after)
    b.if_end(g_det_gate)
    b.if_end(g_show_det)

    g_preview_exit = new_uuid()
    b.if_start(
        g_preview_exit,
        4,
        var_ref("User Choice"),
        str_val="preview",
        wiring_comment="- Input checks User Choice == preview for unified zero-write exit",
    )
    b.render_reports(
        [("lit", "未写入 Apple 健康或账本\n"), ("out", (u_compact_body, "Text"))],
        [("lit", "未写入 Apple 健康或账本\n\n"), ("out", (u_full_detail_body, "Text"))],
    )
    g_prev_big = new_uuid()
    b.if_start(
        g_prev_big,
        2,
        var_ref("Records Count"),
        num_val="3",
        wiring_comment="- Input checks Records Count > 3 to keep preview report compact with optional detail viewer",
    )
    g_prev_menu = new_uuid()
    b.menu_start(
        g_prev_menu,
        [("lit", "预览完成\n"), ("var", "Report Summary")],
        ["完成", "查看明细"],
        wiring_comment="- Menu prompt shows compact preview completion report with optional full details",
    )
    b.menu_case(g_prev_menu, "完成")
    b.exit_shortcut()
    b.menu_case(g_prev_menu, "查看明细")
    b.show_result([("var", "Report Details")])
    b.exit_shortcut()
    b.menu_end(g_prev_menu)
    b.if_else(g_prev_big)
    b.fail_and_exit(
        "预览完成",
        [("var", "Report Summary")],
    )
    b.if_end(g_prev_big)
    b.if_end(g_preview_exit)

    # ------------------------------------------------------------------
    # Stage 5: Concurrency Re-Check, Numeric Type Coercion & 5-Save WAL Writes
    # ------------------------------------------------------------------
    b.comment("--- 阶段五：并发复查、数值类型强转、合并 5 次持久化 WAL 账本与 HealthKit 写入 ---")
    b.add("is.workflow.actions.file.createfolder", {"WFFilePath": LEDGER_FOLDER_PATH})

    for cname in (
        "Success Count",
        "Skipped Count",
        "Conflict Count",
        "Failed Count",
        "Written Calories",
        "Written Protein",
        "Written Carbs",
        "Written Fat",
        "Brief Result Count",
    ):
        b.set_var(cname, out_ref(u_zero, "Number"))
    b.set_text_var("Brief Result Lines", [("lit", "NONE")])
    b.set_text_var("Full Result Lines", [("lit", "--- 各餐执行明细 ---\n")])

    g_write_loop = new_uuid()
    b.repeat_each_start(
        g_write_loop,
        var_ref("Normalized Records"),
        wiring_comment="- Input iterates over Normalized Records using Repeat Item",
    )
    b.set_var("W Record", var_ref("Repeat Item"))
    b.set_var("Write Index", var_ref("Repeat Index"))
    u_wid = b.get_dict_val(var_ref("W Record"), [("lit", "id")], custom_name="W ID")
    u_wdt = b.get_dict_val(var_ref("W Record"), [("lit", "datetime")], custom_name="W Datetime")
    u_wdd = b.get_dict_val(var_ref("W Record"), [("lit", "date_display")], custom_name="W Date Display")
    u_wlbl = b.get_dict_val(var_ref("W Record"), [("lit", "label")], custom_name="W Label")
    u_wbrief = b.get_dict_val(var_ref("W Record"), [("lit", "brief_name")], custom_name="W Brief Name")
    u_wcal_raw = b.get_dict_val(var_ref("W Record"), [("lit", "calories")], custom_name="W Calories Raw")
    u_wpro_raw = b.get_dict_val(var_ref("W Record"), [("lit", "protein")], custom_name="W Protein Raw")
    u_wcarb_raw = b.get_dict_val(var_ref("W Record"), [("lit", "carbs")], custom_name="W Carbs Raw")
    u_wfat_raw = b.get_dict_val(var_ref("W Record"), [("lit", "fat")], custom_name="W Fat Raw")
    u_wfp = b.get_dict_val(var_ref("W Record"), [("lit", "fingerprint")], custom_name="W FP")
    u_w_dmode = b.get_dict_val(var_ref("W Record"), [("lit", "date_mode")], custom_name="W Date Mode")
    u_w_eymd = b.get_dict_val(var_ref("W Record"), [("lit", "expected_ymd")], custom_name="W Expected YMD")
    u_w_eepoch = b.get_dict_val(var_ref("W Record"), [("lit", "expected_epoch")], custom_name="W Expected Epoch")
    u_wact = b.get_dict_val(var_ref("W Record"), [("lit", "action")], custom_name="W Action")
    b.set_text_var("W Action", [("out", (u_wact, "W Action"))])

    # Coerce extracted Dictionary Values to typed Numbers before numeric > 0 conditionals & HealthKit
    u_wcal_num = b.coerce_number(out_ref(u_wcal_raw, "W Calories Raw"))
    u_wpro_num = b.coerce_number(out_ref(u_wpro_raw, "W Protein Raw"))
    u_wcarb_num = b.coerce_number(out_ref(u_wcarb_raw, "W Carbs Raw"))
    u_wfat_num = b.coerce_number(out_ref(u_wfat_raw, "W Fat Raw"))

    # Concurrency race re-check for records initially classified as 待写入
    g_recheck = new_uuid()
    b.if_start(
        g_recheck,
        4,
        var_ref("W Action"),
        str_val="待写入",
        wiring_comment="- Input checks W Action == 待写入 to re-check ledger file for concurrent writes",
    )
    u_re_file = b.open_ledger_file([("out", (u_wid, "W ID"))])
    g_re_exists = new_uuid()
    b.if_start(
        g_re_exists,
        100,
        out_ref(u_re_file, "File"),
        wiring_comment="- Input checks if a concurrent instance wrote the ledger file",
    )
    b.inspect_ledger(u_re_file, tok_out(u_wid, "W ID"))
    g_re_valid = new_uuid()
    b.if_start(
        g_re_valid, 5, var_ref("Ledger Snapshot"), str_val=INVALID_LEDGER_SNAPSHOT,
        wiring_comment="- Input checks the concurrent ledger has a valid snapshot",
    )
    g_re_fp = new_uuid()
    b.if_start(
        g_re_fp,
        5,
        var_ref("Ledger Canonical FP"),
        str_val=tok_out(u_wfp, "W FP"),
        wiring_comment="- Input compares Ledger Canonical FP against W FP",
    )
    b.set_text_var("W Action", [("lit", "冲突阻止")])
    b.if_else(g_re_fp)
    g_re_st = new_uuid()
    b.if_start(
        g_re_st,
        4,
        var_ref("Ledger Status"),
        str_val="completed",
        wiring_comment="- Input checks Ledger Status == completed",
    )
    b.set_text_var("W Action", [("lit", "已写跳过")])
    b.if_else(g_re_st)
    b.set_text_var("W Action", [("lit", "并发保护")])
    b.if_end(g_re_st)
    b.if_end(g_re_fp)
    b.if_else(g_re_valid)
    b.set_text_var("W Action", [("lit", "账本损坏阻止")])
    b.if_end(g_re_valid)
    b.if_end(g_re_exists)
    b.if_end(g_recheck)

    # Dispatch on final W Action
    g_w_skip = new_uuid()
    b.if_start(
        g_w_skip,
        4,
        var_ref("W Action"),
        str_val="已写跳过",
        wiring_comment="- Input checks W Action == 已写跳过",
    )
    b.add_to_number_var("Skipped Count", "1")
    b.set_text_var("Brief Result Item", [("lit", "[跳过] "), ("out", (u_wbrief, "W Brief Name"))])
    b.set_text_var(
        "Full Result Lines",
        [
            ("var", "Full Result Lines"),
            ("lit", "[跳过] "),
            ("out", (u_wdd, "W Date Display")),
            ("lit", " | "),
            ("out", (u_wlbl, "W Label")),
            ("lit", " ("),
            ("out", (u_wid, "W ID")),
            ("lit", ")\n"),
        ],
    )
    b.if_else(g_w_skip)

    g_w_conf = new_uuid()
    b.if_multi_start(
        g_w_conf,
        0,
        [
            {"WFCondition": 4, "WFConditionalActionString": "冲突阻止", "WFInput": cond_input(var_ref("W Action"))},
            {"WFCondition": 4, "WFConditionalActionString": "账本损坏阻止", "WFInput": cond_input(var_ref("W Action"))},
        ],
        wiring_comment="- Input checks W Action is 冲突阻止 or 账本损坏阻止",
    )
    b.add_to_number_var("Conflict Count", "1")
    b.set_text_var("Brief Result Item", [("lit", "[阻止] "), ("out", (u_wbrief, "W Brief Name"))])
    b.set_text_var(
        "Full Result Lines",
        [
            ("var", "Full Result Lines"),
            ("lit", "["),
            ("var", "W Action"),
            ("lit", "] "),
            ("out", (u_wdd, "W Date Display")),
            ("lit", " | "),
            ("out", (u_wlbl, "W Label")),
            ("lit", " ("),
            ("out", (u_wid, "W ID")),
            ("lit", ")\n"),
        ],
    )
    b.if_else(g_w_conf)

    g_w_race = new_uuid()
    b.if_start(
        g_w_race,
        4,
        var_ref("W Action"),
        str_val="并发保护",
        wiring_comment="- Input checks W Action == 并发保护",
    )
    b.add_to_number_var("Failed Count", "1")
    b.set_text_var("Brief Result Item", [("lit", "[并发] "), ("out", (u_wbrief, "W Brief Name"))])
    b.set_text_var(
        "Full Result Lines",
        [
            ("var", "Full Result Lines"),
            ("lit", "[并发保护] "),
            ("out", (u_wdd, "W Date Display")),
            ("lit", " | "),
            ("out", (u_wlbl, "W Label")),
            ("lit", " (检测到并发实例正在写入)\n"),
        ],
    )
    b.if_else(g_w_race)

    # Retrieve validated native Date directly without string round-tripping, then verify before WAL/HealthKit
    u_rec_date = new_uuid()
    b.add(
        "is.workflow.actions.getitemfromlist",
        {
            "UUID": u_rec_date,
            "WFInput": var_ref("Normalized Dates"),
            "WFItemSpecifier": "Item At Index",
            "WFItemIndex": var_ref("Write Index"),
        },
    )
    b.set_var("Record Date", out_ref(u_rec_date, "Item from List"))
    g_wdate_exists = new_uuid()
    b.if_start(
        g_wdate_exists,
        101,
        var_ref("Record Date"),
        wiring_comment="- Input checks Record Date is non-empty before ledger/Health write",
    )
    b.fail_and_exit(
        "写入日期无效",
        [("lit", "记录「"), ("out", (u_wid, "W ID")), ("lit", "」缺少有效写入日期，为防止误写入当天已安全中止。")],
    )
    b.if_end(g_wdate_exists)

    u_w_epoch = b.seconds_between(tok_var("Record Date"), tok_var("Epoch Origin"))
    u_w_epoch_t = b.text([("out", (u_w_epoch, "Time Between Dates"))])
    u_w_eepoch_t = b.text([("out", (u_w_eepoch, "W Expected Epoch"))])
    g_w_epoch_chk = new_uuid()
    b.if_start(
        g_w_epoch_chk,
        5,
        out_ref(u_w_epoch_t, "Text"),
        str_val=tok_out(u_w_eepoch_t, "Text"),
        wiring_comment="- Input verifies Record Date epoch equals expected stage-3 epoch before Health write",
    )
    b.fail_and_exit(
        "写入日期校验失败",
        [("lit", "记录「"), ("out", (u_wid, "W ID")), ("lit", "」写入时刻与校验阶段不一致，已安全中止。")],
    )
    b.if_end(g_w_epoch_chk)

    b.set_text_var("W FP Text", [("out", (u_wfp, "W FP"))])
    u_w_fp_pref = b.text([("lit", "v2|"), ("out", (u_w_epoch_t, "Text")), ("lit", "|")])
    g_w_fp_chk = new_uuid()
    b.if_start(
        g_w_fp_chk,
        8,
        var_ref("W FP Text"),
        str_val=tok_out(u_w_fp_pref, "Text"),
        wiring_comment="- Input checks W FP starts with v2|<Record Date epoch>| before Health write",
    )
    b.if_else(g_w_fp_chk)
    b.fail_and_exit(
        "写入日期与指纹不一致",
        [("lit", "记录「"), ("out", (u_wid, "W ID")), ("lit", "」写入日期与去重指纹不匹配，已安全中止。")],
    )
    b.if_end(g_w_fp_chk)

    u_w_dmode_t = b.text([("out", (u_w_dmode, "W Date Mode"))])
    u_w_eymd_t = b.text([("out", (u_w_eymd, "W Expected YMD"))])
    g_need_eymd = new_uuid()
    b.if_start(
        g_need_eymd,
        5,
        out_ref(u_w_dmode_t, "Text"),
        str_val="full_iso",
        wiring_comment="- Input checks W Date Mode != full_iso so calendar-date records always verify target YYYY-MM-DD",
    )
    u_w_chk_ymd = b.format_date_custom(tok_var("Record Date"), "yyyy-MM-dd")
    u_w_chk_ymd_t = b.text([("out", (u_w_chk_ymd, "Formatted Date"))])
    g_w_ymd_chk = new_uuid()
    b.if_start(
        g_w_ymd_chk,
        5,
        out_ref(u_w_chk_ymd_t, "Text"),
        str_val=tok_out(u_w_eymd_t, "Text"),
        wiring_comment="- Input verifies Record Date local calendar date matches expected target YYYY-MM-DD",
    )
    b.fail_and_exit(
        "写入日期与目标日期不一致",
        [("lit", "记录「"), ("out", (u_wid, "W ID")), ("lit", "」写入日期与目标日期「"), ("out", (u_w_eymd_t, "Text")), ("lit", "」不一致，已安全中止。")],
    )
    b.if_end(g_w_ymd_chk)
    b.if_end(g_need_eymd)

    b.set_text_var("Should Execute Write", [("lit", "1")])

    g_is_rec = new_uuid()
    b.if_start(
        g_is_rec,
        4,
        var_ref("W Action"),
        str_val="中断待核查",
        wiring_comment="- Input checks W Action == 中断待核查",
    )
    u_wsnapshot = b.get_dict_val(
        var_ref("W Record"), [("lit", "ledger_snapshot")], custom_name="W Ledger Snapshot",
    )
    b.load_recovery_ledger(u_wid, u_wsnapshot)

    u_recovery_labels = b.build_dict([
        dict_text_item("done", [("lit", "已写入")]),
        dict_text_item("zero", [("lit", "零值跳过")]),
        dict_text_item("pending", [("lit", "待确认")]),
        dict_text_item("not_started", [("lit", "尚未写入")]),
    ])
    state_labels: list[tuple[str, Any]] = []
    for key in STATE_KEYS:
        u_state = b.get_dict_val(var_ref("Ledger Entry"), [("lit", key)], custom_name="Recovery State")
        u_label = b.get_dict_val(
            out_ref(u_recovery_labels, "Dictionary"), [("out", (u_state, "Recovery State"))],
            custom_name="Recovery State Label",
        )
        state_labels.append(("out", (u_label, "Recovery State Label")))

    u_rec_prompt = b.text(
        [
            ("lit", "「"),
            ("out", (u_wdd, "W Date Display")),
            ("lit", " | "),
            ("out", (u_wbrief, "W Brief Name")),
            ("lit", "」上次写入中断\n状态：能量 "),
            state_labels[0],
            ("lit", "｜蛋白 "),
            state_labels[1],
            ("lit", "\n碳水 "),
            state_labels[2],
            ("lit", "｜脂肪 "),
            state_labels[3],
            ("lit", "\n记录编号："),
            ("out", (u_wid, "W ID")),
            ("lit", "\n请在 Apple 健康核对「待确认」的项目。拿不准时先稍后处理。"),
        ]
    )
    g_rec_menu = new_uuid()
    recovery_later = "稍后处理"
    recovery_already_written = "待确认项已写，只补其余"
    recovery_not_written = "待确认项未写，一起补写"
    b.menu_start(
        g_rec_menu,
        [("out", (u_rec_prompt, "Text"))],
        [recovery_later, recovery_already_written, recovery_not_written],
        wiring_comment="- Menu prompt displays per-nutrient WAL recovery state",
    )
    b.menu_case(g_rec_menu, recovery_later)
    b.set_text_var("Should Execute Write", [("lit", "0")])
    b.set_text_var("Target Pending State", [("lit", "skip")])
    b.add_to_number_var("Failed Count", "1")
    b.set_text_var("Brief Result Item", [("lit", "[核查] "), ("out", (u_wbrief, "W Brief Name"))])
    b.set_text_var(
        "Full Result Lines",
        [
            ("var", "Full Result Lines"),
            ("lit", "[待核查] "),
            ("out", (u_wdd, "W Date Display")),
            ("lit", " | "),
            ("out", (u_wlbl, "W Label")),
            ("lit", " (暂缓恢复)\n"),
        ],
    )
    b.menu_case(g_rec_menu, recovery_already_written)
    b.set_text_var("Target Pending State", [("lit", "done")])
    b.menu_case(g_rec_menu, recovery_not_written)
    b.set_text_var("Target Pending State", [("lit", "not_started")])
    b.menu_end(g_rec_menu)

    g_do_trans = new_uuid()
    b.if_start(
        g_do_trans,
        4,
        var_ref("Should Execute Write"),
        str_val="1",
        wiring_comment="- Input checks Should Execute Write == 1 to transform pending states and upgrade fingerprint",
    )
    b.load_recovery_ledger(u_wid, u_wsnapshot)
    u_upg_fp = b.set_dict_val(var_ref("Ledger Entry"), [("lit", "fingerprint")], [("out", (u_wfp, "W FP"))])
    b.set_var("Ledger Entry", out_ref(u_upg_fp, "Dictionary"))
    g_st_loop = new_uuid()
    b.repeat_each_start(
        g_st_loop,
        out_ref(u_state_list, "List"),
        wiring_comment="- Input iterates over State Keys List via Repeat Item 2",
    )
    u_cur_s = b.get_dict_val(var_ref("Ledger Entry"), [("var", "Repeat Item 2")], custom_name="Cur State")
    u_cur_st = b.text([("out", (u_cur_s, "Cur State"))])
    g_is_pend = new_uuid()
    b.if_start(
        g_is_pend,
        4,
        out_ref(u_cur_st, "Text"),
        str_val="pending",
        wiring_comment="- Input checks Cur State text == pending",
    )
    u_upd_s = b.set_dict_val(var_ref("Ledger Entry"), [("var", "Repeat Item 2")], [("var", "Target Pending State")])
    b.set_var("Ledger Entry", out_ref(u_upd_s, "Dictionary"))
    b.if_end(g_is_pend)
    b.repeat_each_end(g_st_loop)
    b.if_end(g_do_trans)

    b.if_else(g_is_rec)
    # Normal new write: initialize Ledger Entry in memory only (0 disk writes yet)
    u_ledger_init = b.build_dict(
        [
            dict_text_item("id", [("out", (u_wid, "W ID"))]),
            dict_text_item("fingerprint", [("out", (u_wfp, "W FP"))]),
            dict_text_item("datetime", [("out", (u_wdt, "W Datetime"))]),
            dict_text_item("label", [("out", (u_wlbl, "W Label"))]),
            dict_text_item("status", [("lit", "in_progress")]),
            dict_text_item("calories_state", [("lit", "not_started")]),
            dict_text_item("protein_state", [("lit", "not_started")]),
            dict_text_item("carbs_state", [("lit", "not_started")]),
            dict_text_item("fat_state", [("lit", "not_started")]),
        ]
    )
    b.set_var("Ledger Entry", out_ref(u_ledger_init, "Dictionary"))
    b.if_end(g_is_rec)

    g_exec = new_uuid()
    b.if_start(
        g_exec,
        4,
        var_ref("Should Execute Write"),
        str_val="1",
        wiring_comment="- Input checks Should Execute Write == 1",
    )

    val_map = {
        "calories": out_ref(u_wcal_num, "Calculation Result"),
        "protein": out_ref(u_wpro_num, "Calculation Result"),
        "carbs": out_ref(u_wcarb_num, "Calculation Result"),
        "fat": out_ref(u_wfat_num, "Calculation Result"),
    }
    for json_key, sample_type, unit, state_key, total_var, _ in NUTRIENT_SPECS:
        val_att = val_map[json_key]
        u_sval = b.get_dict_val(var_ref("Ledger Entry"), [("lit", state_key)], custom_name=f"Read {state_key}")
        u_stxt = b.text([("out", (u_sval, f"Read {state_key}"))])
        g_ns = new_uuid()
        b.if_start(
            g_ns,
            4,
            out_ref(u_stxt, "Text"),
            str_val="not_started",
            wiring_comment=f"- Input checks {state_key} == not_started before logging {sample_type}",
        )
        g_gt0 = new_uuid()
        b.if_start(
            g_gt0,
            2,
            val_att,
            num_val="0",
            wiring_comment=f"- Input checks coerced numeric {json_key} > 0 before writing {sample_type} to Health",
        )
        u_pend = b.set_dict_val(var_ref("Ledger Entry"), [("lit", state_key)], [("lit", "pending")])
        b.set_var("Ledger Entry", out_ref(u_pend, "Dictionary"))
        b.save_ledger_and_verify("Ledger Entry", [("out", (u_wid, "W ID"))])

        b.log_health(sample_type, unit, val_att, "Record Date")

        u_done = b.set_dict_val(var_ref("Ledger Entry"), [("lit", state_key)], [("lit", "done")])
        b.set_var("Ledger Entry", out_ref(u_done, "Dictionary"))
        b.add_to_number_var(total_var, val_att)

        b.if_else(g_gt0)
        u_zero_s = b.set_dict_val(var_ref("Ledger Entry"), [("lit", state_key)], [("lit", "zero")])
        b.set_var("Ledger Entry", out_ref(u_zero_s, "Dictionary"))
        b.if_end(g_gt0)
        b.if_end(g_ns)

    u_terminal = b.match_text(
        b.ledger_state_parts(var_ref("Ledger Entry")), "^" + TERMINAL_STATE_VECTOR_REGEX,
    )
    u_terminal_count = b.count_items(out_ref(u_terminal, "Matches"))
    g_incomplete = new_uuid()
    b.if_start(
        g_incomplete, 0, out_ref(u_terminal_count, "Count"), num_val="1",
        wiring_comment="- Input checks all four nutrient states are terminal before marking the ledger complete",
    )
    b.fail_and_exit(
        "本地账本状态未完成",
        [("lit", "四项营养状态尚未全部完成。已停止批次并保留最近一次保存的账本，请核查后再运行。")],
    )
    b.if_end(g_incomplete)

    u_comp = b.set_dict_val(var_ref("Ledger Entry"), [("lit", "status")], [("lit", "completed")])
    b.set_var("Ledger Entry", out_ref(u_comp, "Dictionary"))
    b.save_ledger_and_verify("Ledger Entry", [("out", (u_wid, "W ID"))])

    b.add_to_number_var("Success Count", "1")
    b.set_text_var(
        "Brief Result Item",
        [
            ("lit", "[成功] "),
            ("out", (u_wbrief, "W Brief Name")),
            ("lit", " "),
            ("out", (u_wcal_num, "Calculation Result")),
            ("lit", "kcal"),
        ],
    )
    b.set_text_var(
        "Full Result Lines",
        [
            ("var", "Full Result Lines"),
            ("lit", "[成功] "),
            ("out", (u_wdd, "W Date Display")),
            ("lit", " | "),
            ("out", (u_wlbl, "W Label")),
            ("lit", " ("),
            ("out", (u_wcal_num, "Calculation Result")),
            ("lit", " kcal)\n"),
        ],
    )
    b.if_end(g_exec)
    b.if_end(g_w_race)
    b.if_end(g_w_conf)
    b.if_end(g_w_skip)

    g_res_cap = new_uuid()
    b.if_start(
        g_res_cap,
        0,
        var_ref("Brief Result Count"),
        num_val="3",
        wiring_comment="- Input checks Brief Result Count < 3 to prevent final report overflow",
    )
    g_res_first = new_uuid()
    b.if_start(
        g_res_first,
        0,
        var_ref("Brief Result Count"),
        num_val="1",
        wiring_comment="- Input checks Brief Result Count < 1 to set initial Brief Result Lines row",
    )
    b.set_text_var("Brief Result Lines", [("var", "Brief Result Item")])
    b.if_else(g_res_first)
    b.set_text_var(
        "Brief Result Lines",
        [("var", "Brief Result Lines"), ("lit", "\n"), ("var", "Brief Result Item")],
    )
    b.if_end(g_res_first)
    b.add_to_number_var("Brief Result Count", "1")
    b.if_end(g_res_cap)
    b.repeat_each_end(g_write_loop)

    b.comment("--- 展示写入结果统计（含溢出保护、查看完整结果及可选性能计时） ---")
    g_more_res = new_uuid()
    b.if_start(
        g_more_res,
        2,
        var_ref("Records Count"),
        num_val="3",
        wiring_comment="- Input checks Records Count > 3 to append overflow hint to Brief Result Lines",
    )
    u_more_r_cnt = b.math_op(var_ref("Records Count"), "3", op="-")
    b.set_text_var(
        "Brief Result Lines",
        [
            ("var", "Brief Result Lines"),
            ("lit", "\n…另有 "),
            ("out", (u_more_r_cnt, "Calculation Result")),
            ("lit", " 条，可点「查看完整结果」"),
        ],
    )
    b.if_end(g_more_res)

    u_fin_hdr = b.text(
        [
            ("lit", "成功 "),
            ("var", "Success Count"),
            ("lit", "｜跳过 "),
            ("var", "Skipped Count"),
            ("lit", "｜冲突 "),
            ("var", "Conflict Count"),
            ("lit", "｜待核 "),
            ("var", "Failed Count"),
            ("lit", "\n实写 "),
            ("var", "Written Calories"),
            ("lit", " kcal｜蛋"),
            ("var", "Written Protein"),
            ("lit", " 碳"),
            ("var", "Written Carbs"),
            ("lit", " 脂"),
            ("var", "Written Fat"),
            ("lit", " g"),
        ]
    )
    b.set_text_var(
        "Final Summary",
        [
            ("out", (u_fin_hdr, "Text")),
            ("lit", "\n"),
            ("var", "Brief Result Lines"),
        ]
    )
    g_all_done = new_uuid()
    b.if_multi_start(
        g_all_done,
        1,
        [
            {"WFCondition": 0, "WFNumberValue": "1", "WFInput": cond_input(var_ref(name))}
            for name in ("Skipped Count", "Conflict Count", "Failed Count", "Preview Recover Count")
        ],
        wiring_comment="- Input checks skipped, conflict, and recovery counts are zero for the shorter success report",
    )
    b.set_text_var(
        "Final Summary",
        [
            ("lit", "已写入 "),
            ("var", "Success Count"),
            ("lit", " 餐 · "),
            ("var", "Written Calories"),
            ("lit", " kcal"),
        ],
    )
    b.if_end(g_all_done)
    b.render_reports(
        [("var", "Final Summary")],
        [("out", (u_fin_hdr, "Text")), ("lit", "\n\n"), ("var", "Full Result Lines")],
    )

    g_fin_big = new_uuid()
    b.if_start(
        g_fin_big,
        2,
        var_ref("Records Count"),
        num_val="3",
        wiring_comment="- Input checks Records Count > 3 to avoid final alert overflow",
    )
    g_fin_menu = new_uuid()
    b.menu_start(
        g_fin_menu,
        [("lit", "饮食记录完成\n"), ("var", "Report Summary")],
        ["完成", "查看完整结果"],
        wiring_comment="- Menu prompt displays compact final write summary with optional full result viewer",
    )
    b.menu_case(g_fin_menu, "完成")
    b.exit_shortcut()
    b.menu_case(g_fin_menu, "查看完整结果")
    b.show_result([("var", "Report Details")])
    b.exit_shortcut()
    b.menu_end(g_fin_menu)
    b.if_else(g_fin_big)
    b.show_alert("饮食记录完成", [("var", "Report Summary")], cancel_shown=False)
    b.if_end(g_fin_big)

    return {
        "WFWorkflowName": SHORTCUT_DISPLAY_NAME,
        "WFWorkflowClientVersion": "2700.0.4",
        "WFWorkflowHasOutputFallback": False,
        "WFWorkflowHasShortcutInputVariables": True,
        "WFWorkflowIcon": {
            "WFWorkflowIconGlyphNumber": ICON_GLYPH_NUMBER,
            "WFWorkflowIconStartColor": ICON_START_COLOR,
        },
        "WFWorkflowImportQuestions": [],
        "WFWorkflowInputContentItemClasses": [
            "WFStringContentItem",
            "WFURLContentItem",
        ],
        "WFWorkflowMinimumClientVersion": 900,
        "WFWorkflowMinimumClientVersionString": "900",
        "WFWorkflowOutputContentItemClasses": [],
        "WFWorkflowTypes": ["ActionExtension"],
        "WFWorkflowActions": b.actions,
    }


def main() -> int:
    out_path = Path(__file__).resolve().parent / "AI饮食记录.xml"
    plist = build_shortcut_plist()
    with out_path.open("wb") as f:
        plistlib.dump(plist, f, fmt=plistlib.FMT_XML)
    print(f"Generated {out_path} ({out_path.stat().st_size} bytes, {len(plist['WFWorkflowActions'])} actions)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
