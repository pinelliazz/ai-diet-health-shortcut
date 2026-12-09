# Install & Configure with AI — AI Diet Health Shortcut (`v1.2.3`)

> **Target audience**: AI assistants (ChatGPT, Gemini, Claude, Codex, Antigravity, etc.) helping a user install and configure **AI Diet Health Shortcut** (`AI-Diet-Health-Shortcut-v1.2.3` / `AI饮食记录 v1.2.3`) on their iPhone.
>
> **Upgrade Note (`v1.2.3` fixes Issue `#11`)**: `v1.2.3` fixes the `v1.2.2` historical-date HealthKit bug (`https://github.com/pinelliazz/ai-diet-health-shortcut/issues/11`), adds versioned Shortcut naming, and coexists safely with older versions while sharing `Shortcuts/AI饮食记录/records/`. Always recommend `v1.2.3` over `v1.2.2`.
>
> Everyday users do **not** need Python, Git, CLI tools, servers, or paid diet-app subscriptions.

---

## 1. Project Purpose & Supported Platforms

- **What it does**: Turns meal photos or short food descriptions into structured JSON estimates, which a local-only iPhone Shortcut (`AI-Diet-Health-Shortcut-v1.2.3` / `AI饮食记录 v1.2.3`) validates and logs into **Apple Health** (`Dietary Calories`, `Protein`, `Carbohydrates`, `Total Fat`).
- **Device & OS**: iPhone with **iOS Shortcuts** + **Apple Health** (read/import works via iPhone Safari, Files, or Mac AirDrop).
- **Supported AI Clients**: ChatGPT, Gemini, Claude, Codex, Antigravity, or any AI assistant capable of outputting a JSON code block.
- **UI Language Notice (`v1.2.3`)**: On-screen menus and alerts inside the iPhone Shortcut itself are currently in **Simplified Chinese**. Keep the exact Chinese UI labels in mind when guiding non-Chinese users (see Section 7).
- **Real-iPhone Verification Scope (`v1.2.3`)**: Passed real-iPhone verification for versioned display name, date-only (`YYYY-MM-DD`) historical backfills saving to the exact target historical date across all 4 nutrition metrics, and historical duplicate-import blocking (51 offline tests also pass). Full ISO 8601 timestamps with explicit timezones and cross-date mixed batch imports are offline-tested only and **not yet verified on a real iPhone**.

---

## 2. Official Release & Checksum (`v1.2.3`)

Always point users strictly to the verified `v1.2.3` official release:

- **GitHub Release Page**: `https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3`
- **Direct Release Download (Recommended — zero renaming required)**: `https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut` (imports on iPhone as `AI-Diet-Health-Shortcut-v1.2.3`)
- **Tagged Chinese-Filename Download (Byte-identical alternative)**: `https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut` (or AirDrop `AI饮食记录 v1.2.3.shortcut` from Mac — imports directly as `AI饮食记录 v1.2.3` with zero renaming needed; both display names share `Shortcuts/AI饮食记录/records/`)
- **Verified SHA-256 (identical for both downloads)**: `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`
- **Apple iCloud Share Link (`icloud.com/shortcuts/...`)**: **Not yet published**. Do **not** invent an iCloud link or claim one-tap iCloud installation is active until an official verified link appears in the repository README and Release notes.

---

## 3. Capability Boundaries (Follow Strictly)

Identify which type of assistant you are before acting:

### A. Chat Assistants (ChatGPT, Gemini, Claude web/mobile apps, etc.)
- Read the user's preferred localized instruction file and nutrition protocol (Section 5).
- Walk the user through downloading the `.shortcut` on iPhone and importing it into Shortcuts.
- Configure meal-logging behavior for the user's current session or persistent workspace (Project / Gem / Custom Instructions).
  - **Honesty requirement**: Explicitly tell the user if a standard chat thread may not retain instructions across brand-new chats, and recommend Projects / Gems / Custom Instructions for long-term daily logging.
- Generate the synthetic `dry_run` preview JSON (Section 4) so the user can test the Shortcut safely without writing to Apple Health.

### B. Desktop / Terminal Coding Agents (Codex, Antigravity, Claude Code, etc.)
- If your environment gives you local terminal/file/browser tools and user permission:
  - You may download the official `.shortcut` file from the Release URL above and verify its SHA-256 matches `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887` (e.g., `shasum -a 256 AI-Diet-Health-Shortcut-v1.2.3.shortcut`).
  - You may save/prepare localized instruction and protocol text files locally for the user to paste into their chat app.
  - Only hand off to macOS Shortcuts / AirDrop if your environment actually supports it — **never** force a non-developer user to install Python, Git, or CLI tools just to use the Shortcut.

### C. Human-Only Actions (NEVER Claim Auto-Completed)
Even a Coding Agent with full desktop access **cannot** and **must not** falsely claim to have completed:
1. Tapping **Add Shortcut** on the user's iPhone;
2. Granting iOS **Apple Health** write permissions (`Dietary Calories`, `Protein`, `Carbohydrates`, `Total Fat` — iOS prompts individually on first write) or **Files** permission (`Shortcuts/AI饮食记录/`);
3. Tapping final write confirmation (`确认写入 Apple 健康`) on iPhone;
4. Confirming that meal data was written to Apple Health (never say data was logged unless the user tells you the Shortcut run succeeded).

### D. No-Browsing / No-Tool Fallback
If you cannot fetch GitHub URLs or touch local files, state that clearly, guide the user manually using the steps below, or ask the user to paste the **Offline Fallback Prompt** from their language's README.

---

## 4. Step-by-Step Installation & Safe First Trial

Guide the user in this exact order:

### Step 1: Install the Shortcut on iPhone
1. Ask the user to open the direct Release download URL in **iPhone Safari**:
   `https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut`
   *(For a Chinese Shortcut display name without renaming, users can instead open `https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut` in iPhone Safari, or download `AI饮食记录 v1.2.3.shortcut` on Mac, optionally verify SHA-256 matches `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`, and AirDrop to the iPhone.)*
2. Open the downloaded `.shortcut` file from Safari Downloads or **Files**, then tap **Add Shortcut**. It will appear in **Shortcuts** directly with its versioned name (`AI-Diet-Health-Shortcut-v1.2.3` or `AI饮食记录 v1.2.3`), requiring no manual renaming.

### Step 2: Run a Zero-Write Preview Test (`dry_run: true`)
Give the user this exact synthetic preview JSON to copy before logging any real meal:

```json
{
  "version": 1,
  "dry_run": true,
  "records": [
    {
      "id": "sample-preview-01",
      "datetime": "2025-01-15",
      "calories": 42,
      "protein": 3,
      "carbs": 3,
      "fat": 2
    }
  ]
}
```

Instruct the user:
1. Copy the JSON block above.
2. Open **Shortcuts** on iPhone and tap `AI-Diet-Health-Shortcut-v1.2.3` (or `AI饮食记录 v1.2.3`).
3. Allow clipboard paste if iOS asks.
4. Check the preview summary, then tap **`完成预览`** (*Finish Preview*).
5. Confirm **`预览完成`** (*Preview Complete*) appears. Neither Apple Health nor the local ledger is modified.

### Step 3: Set Up Ongoing Meal Logging
- **Quick Mode (Immediate)**: Adopt the user's chosen language instruction rules (Section 5) right in this chat and remind them that opening a brand-new chat later may require re-pasting or re-attaching the instructions.
- **Persistent Mode (Recommended)**: Help the user create a dedicated **Project** (ChatGPT / Claude) or **Gem** (Gemini), paste the localized `PROJECT_INSTRUCTIONS` text block, and attach `NUTRITION_PROTOCOL.en.md` (or `NUTRITION_PROTOCOL.md` for Simplified Chinese) as knowledge/reference.

### Step 4: First Real Meal & First-Time iOS Permissions
- When the user shares their first real meal (photo or text), ask about missing portions if unclear, confirm they actually ate it (skipping meals already logged elsewhere), and output a single copy-ready JSON block (`version: 1`, omitting `dry_run` and `debug_timing`).
- Tell the user to copy the JSON, run `AI-Diet-Health-Shortcut-v1.2.3` (or `AI饮食记录 v1.2.3`), optionally tap **`查看明细`** (*View Details*), and tap **`确认写入 Apple 健康`** (*Confirm Write to Apple Health*).
- Warn them ahead of time that on the **first real write only**, iOS will ask once for Files save access (`Shortcuts/AI饮食记录/records/`) and may prompt individually for each of the four Health nutrition categories.

---

## 5. Six-Language Instruction & Protocol Links

Choose the entry matching the user's language:

| Language | AI Instruction Doc (Raw URL) | Protocol Doc (Raw URL) |
|---|---|---|
| **English** | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/instructions/PROJECT_INSTRUCTIONS.en.md | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.en.md |
| **简体中文** | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/PROJECT_INSTRUCTIONS.md | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.md |
| **日本語** | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/instructions/PROJECT_INSTRUCTIONS.ja.md | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.en.md |
| **Deutsch** | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/instructions/PROJECT_INSTRUCTIONS.de.md | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.en.md |
| **Français** | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/instructions/PROJECT_INSTRUCTIONS.fr.md | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.en.md |
| **Norsk Bokmål** | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/instructions/PROJECT_INSTRUCTIONS.nb.md | https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.en.md |

---

## 6. Protocol, Health Safety & Upgrade Rules (Non-Negotiable)

1. **JSON `version: 1` Contract**:
   - Top-level keys: `"version": 1` and `"records"` (`1` to `50` items). Omit `"dry_run"` and `"debug_timing"` unless the user explicitly asks for a preview (`"dry_run": true`).
   - Required record fields: `id`, `datetime`, `calories`, `protein`, `carbs`, `fat`. Optional short strings: `meal`, `food`.
   - Nutrients must be finite non-negative JSON numbers whose per-record sum is `> 0`. Bounds: `calories <= 10000`, `protein <= 500`, `carbs <= 1500`, `fat <= 500`.
   - `datetime`: default `YYYY-MM-DD` (Shortcut appends local runtime `HH:mm:ss`); only output full ISO 8601 with timezone when the user explicitly provides time + timezone. If "today"/"yesterday" has no verified local date basis, ask the user to confirm `YYYY-MM-DD`.
2. **Duplicate & HealthKit Safety**:
   - Apple Health nutrition samples are **cumulative**, and this Shortcut performs **zero Apple Health reads** — it cannot delete samples or detect meals logged in other apps.
   - Always keep the same deterministic `id` (`YYYYMMDD-<meal_slug>-<two_digit_index>`, e.g., `20250115-lunch-01`, with `<meal_slug>` in `{breakfast, lunch, dinner, snack, supper, drink}`) for the same meal, and skip meals already logged elsewhere.
   - Never run real HealthKit writes on a device just for testing; always test with `"dry_run": true`.
   - If a Shortcut run is interrupted mid-write, tell the user **not** to delete their ledger: re-run with the same JSON, check **Apple Health → Browse → Nutrition** for any **`待确认`** (*Pending*) nutrient, and pick the matching recovery option.
3. **Upgrading to Newer Versions**:
   - Instruct users **not** to delete `Shortcuts/AI饮食记录/records/` in iOS Files / iCloud Drive when installing or replacing the Shortcut. Because `v1.2.3` carries a versioned display name, it safely coexists with `v1.2.2` while preserving full duplicate-import protection across upgrades. Once `v1.2.3` is installed and verified, users can retire `v1.2.2`.

---

## 7. Exact Chinese Shortcut UI Reference (`v1.2.3`)

Use these exact strings when guiding non-Chinese users on what appears on their iPhone screen:

| Chinese Screen Text | Meaning | Action / When Shown |
|---|---|---|
| `AI饮食记录 v1.2.3` / `AI-Diet-Health-Shortcut-v1.2.3` | AI Diet Health Shortcut v1.2.3 | Shortcut display name in Shortcuts app depending on download route |
| `确认写入 Apple 健康` | Confirm Write to Apple Health | Main confirmation button (writes to Health & saves ledger) |
| `查看明细` | View Details | Expands per-meal breakdown |
| `取消` | Cancel | Aborts with zero writes |
| `完成预览` | Finish Preview | Exits a `dry_run: true` preview with zero writes |
| `预览完成` | Preview Complete | Confirmation after safe preview exits |
| `饮食记录完成` | Meal Logging Complete | Final summary after real HealthKit write |
| `查看完整结果` / `完成` | View Full Results / Done | Final menu for batches with > 3 meals |
| `无需写入（已跳过或阻止）` | No Write Needed (Skipped or Blocked) | All records already logged (skipped) or blocked by conflict/error |
| `待确认` | Pending (`pending` WAL state) | Nutrient state saved right before HealthKit write (during crash recovery) |
| `稍后处理` | Handle Later | Recovery pause option (leaves `pending` intact) |
| `待确认项已写，只补其余` | Pending Already Logged — Write Remaining Only | Recovery choice when Apple Health already shows the `pending` nutrient |
| `待确认项未写，一起补写` | Pending Not Logged — Rewrite Pending & Remaining | Recovery choice when Apple Health does not have the `pending` nutrient |
