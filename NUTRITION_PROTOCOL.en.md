🌐 **Languages**: [English](NUTRITION_PROTOCOL.en.md) | [简体中文](NUTRITION_PROTOCOL.md)

# AI Diet Health Shortcut JSON Protocol

The current input protocol is `version: 1`. All meals and numbers below are synthetic examples. For a zero-write first trial, copy the `dry_run` example in [README.md](README.md).

## Input Format

The top-level payload is a JSON object. `version` is fixed to the integer `1`. `records` is an array of 1 to 50 meal objects, one object per meal.

```json
{
  "version": 1,
  "records": [
    {
      "id": "20250115-lunch-01",
      "datetime": "2025-01-15",
      "calories": 510,
      "protein": 27,
      "carbs": 60,
      "fat": 18,
      "meal": "Lunch",
      "food": "Tofu rice bowl (synthetic sample)"
    }
  ]
}
```

### Record Fields

| Field | Type | Required | Purpose & Range |
| --- | --- | --- | --- |
| `id` | String | Yes | Deduplication key. 2–64 ASCII letters, digits, `.`, `_`, or `-`, starting with an alphanumeric character, no `..`, unique within the batch |
| `datetime` | String | Yes | Local calendar date `YYYY-MM-DD`, or timezone-aware ISO 8601 timestamp `YYYY-MM-DDTHH:mm[:ss](Z\|±HH:MM)` |
| `calories` | Number | Yes | Dietary Energy, `0` to `10000` kcal |
| `protein` | Number | Yes | Protein, `0` to `500` g |
| `carbs` | Number | Yes | Carbohydrates, `0` to `1500` g |
| `fat` | Number | Yes | Total Fat, `0` to `500` g |
| `meal` | String | No | Meal label for UI display and ledger annotation |
| `food` | String | No | Food description for UI display and ledger annotation |

All four nutrition fields must be finite non-negative JSON numbers (decimals allowed), and their sum must be strictly greater than zero. Missing nutrition fields cause the import to be rejected (never silently defaulted to `0`). If a nutrient is genuinely zero, pass `0`; the ledger records its state as `zero` and skips writing a zero-value sample. Only the four numeric values and sample timestamp are written to Apple Health; optional `meal` and `food` strings may be stored in the local ledger for display and troubleshooting.

### Preview & Timing Flags

| Top-Level Field | Type | Behavior |
| --- | --- | --- |
| `dry_run` | Boolean or `0` / `1` | When `true` or `1`, performs validation and deduplication pre-checks without writing Apple Health samples or ledger files |
| `debug_timing` | Boolean or `0` / `1` | When `true` or `1`, displays total elapsed seconds including confirmation and OS permission prompts |

Both flags default to off. Omit them in everyday logging.

## Dates & Stable IDs

- `datetime` should reflect the local calendar date on which the meal was eaten. If an AI assistant cannot reliably determine the local calendar date for relative phrases such as "today" or "yesterday", it should ask the user first. Multi-day batches preserve each meal's own date.
- When only the calendar date is known, pass `YYYY-MM-DD`. The Shortcut combines that date with the local `HH:mm:ss` at runtime as the sample timestamp. Re-importing the same `id` on the same date reuses the stored timestamp from an existing valid ledger. Explicit timestamps with timezone offsets may be passed directly when known.
- Recommended ID pattern for new meals: `YYYYMMDD-<meal_slug>-<two-digit index>`, such as `20250115-lunch-01`. Use `breakfast`, `lunch`, `dinner`, `snack`, `supper`, or `drink` for `<meal_slug>`. Always reuse the same `id` when re-estimating or re-importing the same meal.

## Import Methods

- Copy the complete JSON from any source and run the current version of the Shortcut on iPhone (direct downloads from GitHub Releases import by default as **AI-Diet-Health-Shortcut-v1.2.3**, while Mac AirDrop or Chinese-filename tagged downloads import as **AI饮食记录 v1.2.3** — both run identically with zero manual renaming needed and share `Shortcuts/AI饮食记录/records/`).
- If the Shortcut appears in the iOS Share Sheet, you can share selected JSON text directly to it; Share Sheet / URL input takes priority over the Clipboard.
- For URL Scheme launches in compatible browsers or apps, `name=` must match the exact Shortcut display name on your iPhone. Minify the JSON onto one line and UTF-8 URL-encode the entire `text` parameter value (for example with `encodeURIComponent`, encoding `+` in timezone offsets as `%2B` and spaces as `%20`):

```text
# 1) Imported from GitHub Release asset (display name: AI-Diet-Health-Shortcut-v1.2.3):
shortcuts://run-shortcut?name=AI-Diet-Health-Shortcut-v1.2.3&input=text&text=<URL_ENCODED_JSON>

# 2) Imported with Chinese filename via AirDrop / tagged raw download (display name: AI饮食记录 v1.2.3):
shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3&input=text&text=<URL_ENCODED_JSON>
```

## Deduplication, Recovery & Manual Corrections

- Deduplication looks up the ledger for each `id` and compares a canonical fingerprint formatted as `v2|<epoch_seconds>|<calories>|<protein>|<carbs>|<fat>`. Completed records with matching timestamp and macros are skipped automatically; any change to timestamp or nutrition values for an existing `id` blocks the write as a conflict. Changing display-only `meal`/`food` or formatting `510` as `510.0` does not cause a false conflict.
- Legacy `<datetime>|<meal>|<food>|<cal>|<pro>|<carb>|<fat>` fingerprints (including multiline `meal`/`food` descriptions) are still parsed for backward compatibility and upgraded to `v2` upon recovery.
- If a write is interrupted mid-flight, re-run the Shortcut with the same JSON. Inspect any `待确认` (`pending`) nutrients in the Apple Health app first, then choose how to resume; if unsure, choose「**稍后处理**」(Handle Later). The Shortcut re-verifies ledger integrity both before opening the recovery menu and before resuming writes.
- Apple Health accumulates samples. Meals manually entered in the Health app or another nutrition tracker are absent from this Shortcut's ledger and must be excluded from AI JSON output manually. To correct a previously written entry from this Shortcut: first verify and delete the old samples in Apple Health, inspect `AI饮食记录/records/<id>.json` in the Files app, remove that ledger file, and re-import the corrected JSON using the original `id`.
