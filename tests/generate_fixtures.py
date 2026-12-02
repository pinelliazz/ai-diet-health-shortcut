#!/usr/bin/env python3
"""Generate all synthetic v1.2 test fixtures and UTF-8 percent-encoded URL Scheme links."""

import json
from pathlib import Path
from urllib.parse import quote

FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"
FIXTURES_DIR.mkdir(parents=True, exist_ok=True)

SHORTCUT_NAME = "AI饮食记录"
BASE_URL = f"shortcuts://run-shortcut?name={quote(SHORTCUT_NAME, safe='')}&input=text&text="

JSON_FIXTURES = {
    "01_single_meal.json": {
        "version": 1,
        "dry_run": True,
        "debug_timing": True,
        "records": [
            {
                "id": "20261201-lunch-01",
                "datetime": "2026-12-01",
                "calories": 650,
                "protein": 35,
                "carbs": 80,
                "fat": 20,
            }
        ],
    },
    "02_batch_meals.json": {
        "version": 1,
        "dry_run": True,
        "records": [
            {
                "id": "20261201-breakfast-01",
                "datetime": "2026-12-01",
                "meal": "早餐",
                "food": "燕麦牛奶粥配水煮蛋（合成样例）",
                "calories": 420,
                "protein": 22,
                "carbs": 52,
                "fat": 12,
            },
            {
                "id": "20261201-drink-01",
                "datetime": "2026-12-01",
                "meal": "饮品",
                "food": "美式黑咖啡（合成样例）",
                "calories": 5,
                "protein": 0.3,
                "carbs": 0,
                "fat": 0,
            },
            {
                "id": "20261201-dinner-01",
                "datetime": "2026-12-01T19:15:00+08:00",
                "meal": "晚餐",
                "food": "番茄牛肉意面（合成样例）",
                "calories": 690,
                "protein": 38,
                "carbs": 84,
                "fat": 21,
            },
        ],
    },
    "03_duplicate_import.json": {
        "version": 1,
        "dry_run": True,
        "records": [
            {
                "id": "20261201-lunch-01",
                "datetime": "2026-12-01",
                "calories": 650,
                "protein": 35,
                "carbs": 80,
                "fat": 20,
            },
            {
                "id": "20261201-snack-01",
                "datetime": "2026-12-01",
                "meal": "加餐",
                "food": "无糖酸奶（合成样例）",
                "calories": 110,
                "protein": 12,
                "carbs": 7,
                "fat": 3,
            },
        ],
    },
    "04_conflict_same_id.json": {
        "version": 1,
        "dry_run": True,
        "records": [
            {
                "id": "20261201-lunch-01",
                "datetime": "2026-12-01",
                "meal": "午餐",
                "food": "香煎鸡胸肉糙米饭加量版（合成样例）",
                "calories": 780,
                "protein": 42,
                "carbs": 88,
                "fat": 26,
            }
        ],
    },
    "06_missing_fields.json": {
        "version": 1,
        "dry_run": True,
        "records": [
            {
                "id": "20261201-lunch-02",
                "datetime": "2026-12-01",
                "meal": "午餐",
                "food": "缺少蛋白质字段测试（合成样例）",
                "calories": 520,
                "carbs": 75,
                "fat": 12,
            }
        ],
    },
    "07_abnormal_values.json": {
        "version": 1,
        "dry_run": True,
        "records": [
            {
                "id": "20261201-dinner-99",
                "datetime": "2026-12-01T19:00:00+08:00",
                "meal": "晚餐",
                "food": "异常超大热量测试（合成样例）",
                "calories": 25000,
                "protein": -10,
                "carbs": 100,
                "fat": 40,
            }
        ],
    },
    "08_historical_backfill.json": {
        "version": 1,
        "dry_run": True,
        "records": [
            {
                "id": "20261128-dinner-01",
                "datetime": "2026-11-28T19:15:00+08:00",
                "meal": "晚餐",
                "food": "三文鱼沙拉（合成样例）",
                "calories": 580,
                "protein": 36,
                "carbs": 42,
                "fat": 28,
            },
            {
                "id": "20261129-lunch-01",
                "datetime": "2026-11-29",
                "meal": "午餐",
                "food": "蔬菜鸡肉卷（仅日期合成样例）",
                "calories": 610,
                "protein": 32,
                "carbs": 74,
                "fat": 19,
            },
        ],
    },
    "09_chinese_url_encoding.json": {
        "version": 1,
        "dry_run": True,
        "records": [
            {
                "id": "20261201-drink-02",
                "datetime": "2026-12-01T15:05:00+08:00",
                "meal": "饮品",
                "food": "燕麦拿铁（无糖/大杯）+ 全麦苏打饼干 & 坚果15g（合成样例）",
                "calories": 245.5,
                "protein": 6.2,
                "carbs": 29.8,
                "fat": 11.4,
            }
        ],
    },
    "10_user_cancel_dry_run.json": {
        "version": 1,
        "dry_run": True,
        "records": [
            {
                "id": "20261201-supper-01",
                "datetime": "2026-12-01",
                "meal": "夜宵",
                "food": "清蒸鸡胸肉片（合成样例）",
                "calories": 220,
                "protein": 32,
                "carbs": 4,
                "fat": 8,
            }
        ],
    },
    "11_partial_failure_recovery.json": {
        "version": 1,
        "dry_run": True,
        "records": [
            {
                "id": "20261201-lunch-recover",
                "datetime": "2026-12-01T12:40:00+08:00",
                "meal": "午餐",
                "food": "杂粮饭配炖牛肉（合成样例）",
                "calories": 720,
                "protein": 34,
                "carbs": 82,
                "fat": 26,
            }
        ],
    },
    "14_zero_macro_valid.json": {
        "version": 1,
        "dry_run": True,
        "records": [
            {
                "id": "20261201-drink-03",
                "datetime": "2026-12-01",
                "calories": 120,
                "protein": 28,
                "carbs": 0,
                "fat": 0,
            }
        ],
    },
}

INVALID_TEXT = '{"version": 1, "records": [{"id": "broken"'


def main() -> None:
    links_md = [
        "# 合成测试样例 URL Scheme 链接（Safari / 自定义协议备用通道测试，含 `dry_run: true`）\n",
        "> 所有测试 JSON 均为合成样例且包含 `\"dry_run\": true`；建议优先直接复制对应 JSON 文件内容运行快捷指令，也可在 Safari 中点击下方链接拉起测试。\n",
    ]

    for filename, payload in sorted(JSON_FIXTURES.items()):
        path = FIXTURES_DIR / filename
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        compact = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        url = BASE_URL + quote(compact, safe="")
        links_md.append(f"## {filename}\n\n- 链接：`{url}`\n")

    invalid_path = FIXTURES_DIR / "05_invalid_json.txt"
    invalid_path.write_text(INVALID_TEXT + "\n", encoding="utf-8")
    invalid_url = BASE_URL + quote(INVALID_TEXT, safe="")
    links_md.append(f"## 05_invalid_json.txt\n\n- 链接：`{invalid_url}`\n")

    # v2 interrupted ledger fixture (1796186400 == epoch of 2026-12-01T12:40:00+08:00? Compute via python!)
    from datetime import datetime

    epoch_recover = int(datetime.fromisoformat("2026-12-01T12:40:00+08:00").timestamp())
    interrupted_ledger = {
        "id": "20261201-lunch-recover",
        "fingerprint": f"v2|{epoch_recover}|720|34|82|26",
        "datetime": "2026-12-01T12:40:00+08:00",
        "label": "午餐 - 杂粮饭配炖牛肉（合成样例）",
        "status": "in_progress",
        "calories_state": "done",
        "protein_state": "pending",
        "carbs_state": "not_started",
        "fat_state": "not_started",
    }
    (FIXTURES_DIR / "11_interrupted_ledger.json").write_text(
        json.dumps(interrupted_ledger, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    legacy_completed = {
        "id": "20261201-lunch-01",
        "fingerprint": "2026-12-01T12:10:00+08:00|午餐|旧版名称|650.0|35.0|80|20",
        "datetime": "2026-12-01T12:10:00+08:00",
        "meal": "午餐",
        "food": "旧版名称",
        "status": "completed",
        "calories_state": "done",
        "protein_state": "done",
        "carbs_state": "done",
        "fat_state": "done",
    }
    (FIXTURES_DIR / "12_legacy_v11_completed_ledger.json").write_text(
        json.dumps(legacy_completed, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    legacy_interrupted = {
        "id": "20261201-lunch-recover",
        "fingerprint": "2026-12-01T12:40:00+08:00|午餐|旧名|720.0|34|82|26",
        "datetime": "2026-12-01T12:40:00+08:00",
        "meal": "午餐",
        "food": "旧名",
        "status": "in_progress",
        "calories_state": "done",
        "protein_state": "pending",
        "carbs_state": "not_started",
        "fat_state": "not_started",
    }
    (FIXTURES_DIR / "13_legacy_v11_interrupted_ledger.json").write_text(
        json.dumps(legacy_interrupted, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    (FIXTURES_DIR / "test_links.md").write_text("\n".join(links_md), encoding="utf-8")
    print(f"Wrote synthetic v1.2 fixtures to {FIXTURES_DIR}")


if __name__ == "__main__":
    main()
