🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 AI Diet Health Shortcut

[![Release](https://img.shields.io/badge/Release-v1.2.3-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
[![Install with AI](https://img.shields.io/badge/Install%20with%20AI-Guide-blueviolet)](docs/INSTALL_WITH_AI.md)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Trying to lose weight or hit your macros, but tired of logging every single bite?**

Snap a photo or type what you ate. Let ChatGPT, Gemini, or Claude estimate the nutrition, then log **calories, protein, carbs, and fat** straight into **Apple Health** with one free, open-source iPhone Shortcut.

No searching tedious food databases, no manual macro math, and no extra diet-app subscriptions.

> **Honesty & Accuracy Notice**: Nutrition numbers are AI estimates, not lab measurements, and this tool makes **no weight-loss or medical promises**. You review and confirm every import on your iPhone before anything is saved. The Shortcut itself is 100% free and open source (your chosen AI service may have its own plan or usage limits).  
> **UI Language Note (`v1.2.3`)**: On-screen menus inside the iPhone Shortcut are currently in **Simplified Chinese**. See the [Chinese UI Reference Table](#53-chinese-ui-reference-table-v123) below, or help translate the Shortcut UI in our [i18n Roadmap](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n).

---

## 1. Choose How to Install

Pick the option that suits you best — everyday iPhone users do **not** need Python, Git, or developer tools.

### Option A — Install on iPhone *(Recommended for Everyday Users)*

- **⬇️ Direct Release Download (`v1.2.3`)**: [Download `AI-Diet-Health-Shortcut-v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) — open in **Safari on iPhone**, download, tap the file, and tap **Add Shortcut**. It imports directly as **`AI-Diet-Health-Shortcut-v1.2.3`** with **no manual renaming required**.
- **🇨🇳 Chinese Filename Download (Optional, Byte-Identical)**: Prefer the Chinese Shortcut name without renaming? Download [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut) directly from the tagged commit (or AirDrop from Mac) — imports as **`AI饮食记录 v1.2.3`**. Both variants share `Shortcuts/AI饮食记录/records/`.
- **☁️ Apple iCloud One-Tap Link**: *Pending verification.* An official `icloud.com/shortcuts/...` share link built directly from verified `v1.2.3` will be added here once created and independently verified against `source/AI饮食记录.xml`.

### Option B — Install with AI *(Recommended for AI Users)*

Copy this prompt into **ChatGPT, Gemini, Claude, Codex, or Antigravity**:

```text
Please read https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/INSTALL_WITH_AI.md and help me install and configure AI Diet Health Shortcut on my iPhone in English, starting with a safe dry_run preview test.
```

- **Chat Assistants (ChatGPT, Gemini, Claude)**: Read the setup playbook and English instructions, walk you through iPhone import and meal-logging setup, and give you a safe zero-write preview test (`dry_run`).
- **Desktop / Terminal Agents (Codex, Antigravity, etc.)**: Can also download the official `.shortcut`, verify its SHA-256, and prepare local text files — while adding the Shortcut on iPhone and granting **Apple Health** permissions always remain your direct tap on your device.
- *(If your AI cannot browse GitHub links, use the [Offline Fallback Prompt](#offline-fallback-if-your-ai-cannot-open-github-links) below.)*

### Option C — Manual Installation

- **📦 Official Release Page**: [Release `v1.2.3` on GitHub](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
- **🔒 Verified SHA-256**: `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`
- See the [step-by-step manual guide & first-time permissions](#52-manual-installation--first-time-permissions) below.

---

## 2. 3-Step Quick Start

1. **Install & Safe Preview (30s)**: Install `AI-Diet-Health-Shortcut-v1.2.3` (or `AI饮食记录 v1.2.3`) on your iPhone and run the [safe `dry_run` preview](#step-2-run-a-zero-write-preview-first) first — it writes **nothing** to Apple Health.
2. **Set Up Your AI**: Pick [Quick Mode](#quick-mode-start-in-any-chat), [Persistent Mode](#persistent-mode-best-for-daily-use), or the [Offline Fallback](#offline-fallback-if-your-ai-cannot-open-github-links) below.
3. **Snap, Copy, Confirm**: Send your meal photo or description to your AI → copy the nutrition block it gives you → tap **`AI-Diet-Health-Shortcut-v1.2.3`** (or **`AI饮食记录 v1.2.3`**) on iPhone → review and confirm.

---

## 3. Real-Usage Demo

```text
[1. Meal Photo / Text]  ──►  [2. AI Estimates Calories & Macros]
                                       │
                        (Copy & run v1.2.3 Shortcut)
                                       ▼
[4. Saved in Apple Health]  ◄──  [3. Review Summary & Tap Confirm]
```

> **🎬 Real iPhone Demo Coming Soon (Reserved Slot)**  
> A real iPhone screen recording / GIF (meal photo → copy → `v1.2.3` preview → Apple Health) will be placed here once captured using test meals and cleared through our privacy review. *(No simulated or fabricated screenshots are shown here.)*

---

## 4. Core Features

- 📸 **Snap a photo or describe food in plain words** — skip searching ingredient lists item by item.
- 🔥 **Logs 4 essential nutrition metrics**: Dietary Energy (`kcal`), Protein (`g`), Carbohydrates (`g`), and Total Fat (`g`).
- 🍎 **Writes straight to Apple Health**: Fixes the `v1.2.2` historical-date bug ([#11](https://github.com/pinelliazz/ai-diet-health-shortcut/issues/11)). Verified on a real iPhone for versioned display name, `YYYY-MM-DD` historical backfill to the target date, and duplicate-import blocking (full ISO timezone timestamps & cross-date mixed batches pass 51 offline tests and await real-iPhone verification).
- 📅 **Full-day batches & past-day backfills**: Log 1 to 50 meals at once, or backfill yesterday by date without guessing exact timestamps.
- 🛡️ **Anti-duplicate & crash-recovery protection**: Every meal gets a local ledger receipt so re-running the same meal won't double your calories, and interrupted runs can resume safely.
- 🔓 **Free, open source, zero server**: The Shortcut makes **zero network requests** and **zero Apple Health reads** — everything stays on your iPhone.
- 🤖 **Works with your favorite AI**: ChatGPT, Gemini, Claude, or any assistant that can output clean JSON.

---

## 5. AI Setup, Manual Guide, Chinese UI Reference & FAQ

### 5.1 Three Ways to Set Up Your AI Assistant

#### Quick Mode *(Start in Any Chat)*
Paste this into ChatGPT, Gemini, or Claude:

```text
Read https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/instructions/PROJECT_INSTRUCTIONS.en.md and https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.en.md. Follow them strictly whenever I send you meal photos or descriptions.
```

> **Note**: Standard chat threads in many AI apps do **not** always carry instructions over to brand-new conversations. For daily logging, Persistent Mode works much better.

#### Persistent Mode *(Best for Daily Use)*
If you use **ChatGPT Projects**, **Gemini Gems**, or **Claude Projects**:
1. Open [docs/instructions/PROJECT_INSTRUCTIONS.en.md](docs/instructions/PROJECT_INSTRUCTIONS.en.md) and paste the text block into your Project/Gem custom instructions.
2. Attach [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) (canonical Chinese reference: [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)) as a Project knowledge file.
3. All meal chats inside that Project/Gem will stay consistent without repeating rules.

#### Offline Fallback *(If Your AI Cannot Open GitHub Links)*
If your AI client cannot fetch web links, click below to copy the complete self-contained instructions directly into your AI:

<details>
<summary><b>Click to expand & copy full offline AI instructions (English)</b></summary>

```text
Generate JSON for the "AI饮食记录" / AI Diet Health Shortcut series (such as AI-Diet-Health-Shortcut-v1.2.3 or AI饮食记录 v1.2.3) on iPhone based only on the food I actually ate. Follow these rules strictly:

Dates
- Use the local calendar date I provide (you may reuse an explicit date already established in this conversation when it still applies to the meal). If I only say "today" or "yesterday" and you do not have a reliable basis for my current local date, ask me to confirm YYYY-MM-DD first. Keep each meal's own date in multi-day summaries.
- Output YYYY-MM-DD by default. Only output a full ISO 8601 timestamp with timezone offset when I give a specific time and timezone. Omit unknown meal times.

Nutrition Estimation
- Log only meals I actually ate. Skip meals already logged in Apple Health or another nutrition app.
- Output calories (kcal), protein (g), carbs (g), and fat (g). Estimate reasonably from food items and portion sizes, and briefly note any missing details that significantly affect the numbers. Ask me first if there is not enough information to estimate. Use 0 only when genuinely zero.
- Represent all four nutrients as finite non-negative JSON numbers. Their sum per record must be greater than 0. Upper bounds: calories <= 10000, protein <= 500, carbs <= 1500, fat <= 500.

Output Format
- Provide a brief summary first, followed by a single copy-ready JSON code block. Top-level object must contain integer "version": 1 and a "records" array of 1 to 50 meal objects (split by meal).
- Required fields per record: id, datetime, calories, protein, carbs, fat. Optional display labels: meal and food. Keep all JSON keys and units exact.
- Keep the same id for the same meal. For new meals use YYYYMMDD-<meal_slug>-<two_digit_index>, e.g. 20250115-lunch-01, with <meal_slug> in {breakfast, lunch, dinner, snack, supper, drink}. Use unique IDs within a batch.
- Omit dry_run and debug_timing during everyday logging. Only add top-level "dry_run": true when I explicitly ask for a preview test.
- After printing the JSON, remind me to review and confirm the write on my iPhone. Never claim data has been written to Apple Health unless I confirm the Shortcut run succeeded.
```

</details>

---

### 5.2 Manual Installation & First-Time Permissions

#### Step 1: Import on iPhone
1. Open [AI-Diet-Health-Shortcut-v1.2.3.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) in **iPhone Safari** (imports as **`AI-Diet-Health-Shortcut-v1.2.3`** with zero manual renaming needed), or open [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut) / AirDrop from Mac to import as **`AI饮食记录 v1.2.3`**.
2. *(Optional Mac integrity check)* Run `shasum -a 256 AI-Diet-Health-Shortcut-v1.2.3.shortcut` and confirm it equals `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`.
3. Tap the file and choose **Add Shortcut**. *(Optional: add it to your Home Screen, Control Center, or Action Button.)*
4. **Upgrading from `v1.2.2` or earlier?** `v1.2.3` carries a versioned name and coexists safely with older installs. Keep your `Shortcuts/AI饮食记录/records/` folder in Files intact so your duplicate-protection history carries over seamlessly.

#### Step 2: Run a Zero-Write Preview First
Copy this synthetic test JSON and tap **`AI-Diet-Health-Shortcut-v1.2.3`** (or **`AI饮食记录 v1.2.3`**):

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

Allow clipboard access if iOS asks, review the values, then tap **`完成预览`** (*Finish Preview*). When **`预览完成`** (*Preview Complete*) appears, zero Apple Health or ledger changes were made.

#### Step 3: Everyday Use & First-Time Permission Prompts
When you log your first **real** meal and tap **`确认写入 Apple 健康`** (*Confirm Write to Apple Health*):
- iOS asks **once** for permission to save ledger files in **Files** (`Shortcuts/AI饮食记录/records/`).
- iOS prompts **individually** on first write for each of the four Apple Health categories (**Dietary Energy**, **Protein**, **Carbohydrates**, **Total Fat**). After approving once, subsequent daily runs go straight through.

---

### 5.3 Chinese UI Reference Table (`v1.2.3`)

Until Shortcut UI translations ship, use this quick lookup for what appears on your iPhone:

| Chinese Screen Text | English Meaning | When Shown |
|---|---|---|
| `确认写入 Apple 健康` | **Confirm Write to Apple Health** | Main confirmation menu (logs to Health & saves ledger) |
| `查看明细` | **View Details** | Expands scrollable per-meal breakdown |
| `取消` | **Cancel** | Exits immediately with zero writes |
| `完成预览` | **Finish Preview** | Exits a `dry_run: true` preview with zero writes |
| `预览完成` | **Preview Complete** | Confirmation after safe preview finishes |
| `无需写入（已跳过或阻止）` | **No Write Needed (Skipped or Blocked)** | All items were duplicates, conflicts, or invalid |
| `饮食记录完成` | **Meal Logging Complete** | Final summary after HealthKit writes finish |
| `查看完整结果` / `完成` | **View Full Results** / **Done** | Final menu when importing > 3 meals |
| `待确认` | **Pending** (`pending` ledger state) | Nutrient marked pending right before HealthKit write |
| `稍后处理` | **Handle Later** | Recovery pause (keeps `pending` intact safely) |
| `待确认项已写，只补其余` | **Pending Already Logged — Write Remaining Only** | Recovery: after verifying `pending` exists in Apple Health |
| `待确认项未写，一起补写` | **Pending Not Logged — Rewrite Pending & Remaining** | Recovery: after verifying `pending` is missing from Apple Health |

---

### 5.4 FAQ

<details>
<summary><b>Why did iOS ask for permissions separately for each nutrient (and show a Read toggle)?</b></summary>

iOS Shortcuts triggers HealthKit authorization per sample type the first time each nutrient is written, and Apple's standard Shortcuts permission sheet displays both Read and Write toggles. This Shortcut contains **zero Apple Health read actions** (`Find Health Samples` / `Get Details` are banned and verified absent in automated tests).

</details>

<details>
<summary><b>What if I import the same meal twice?</b></summary>

If the meal keeps the same `id` and matching values, `AI饮食记录` automatically skips it so calories are not doubled. If the numbers or date changed under the same `id`, it blocks the write as a conflict.  
**Note**: Because the Shortcut never reads Apple Health, meals you manually added in Apple Health or another app are unknown to the ledger — tell your AI to skip those meals.

</details>

<details>
<summary><b>What if I logged wrong calories by mistake? Can the Shortcut delete them?</b></summary>

No — Apple Health nutrition writes are cumulative and Shortcuts has no Health delete action here. Open **Apple Health → Browse → Nutrition** (select Dietary Energy, Protein, etc. → **Show All Data**) to delete or edit individual samples manually.

</details>

<details>
<summary><b>What if the Shortcut closes or crashes mid-write?</b></summary>

Do **not** delete your ledger files. Re-run `AI饮食记录` with the same JSON. Check Apple Health for any nutrient marked `待确认` (*Pending*), then pick **`待确认项已写，只补其余`** (already saved) or **`待确认项未写，一起补写`** (not saved yet), or **`稍后处理`** if unsure.

</details>

<details>
<summary><b>Why did the Files save popup show my pasted meal JSON?</b></summary>

iOS Shortcuts tracks clipboard Content Attribution on the first save prompt. Only the structured WAL ledger JSON (`Shortcuts/AI饮食记录/records/<id>.json`) is actually written to Files.

</details>

---

## 6. Privacy, Security & Known Limitations

1. **Upstream AI Provider**: Meal photos or text you send to ChatGPT, Gemini, or Claude are governed by that provider's terms and privacy policy.
2. **This Shortcut (`AI饮食记录`)**: Runs 100% locally on your iPhone — **zero network calls** and **zero Apple Health reads**, writing only the 4 nutrition metrics after your explicit confirmation.
3. **Local Files & System Sync**: Per-meal ledger files live under `Shortcuts/AI饮食记录/records/` in iOS **Files**. If iCloud Drive and Apple Health iCloud sync are turned on in iOS Settings, those files and Health records sync under your Apple Account settings.

**Known Limitations (`v1.2.3`)**: On-screen prompts remain Simplified Chinese; duplicate-skip wording refinement is tracked in Issue `#7`; Apple Health samples are cumulative across apps; full ISO 8601 timezone timestamps and cross-date mixed batch imports are covered by 51 offline automated tests and have not yet been verified on a real iPhone. See [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md) for verification records, concurrency bounds, and recovery guarantees.

---

## 7. Community Contributions & Technical Docs

Contributions from every language and background are welcome — from translation reviews and real iOS locale feedback to duplicate-alert UX improvements and native Shortcut UI localization!

- 🌍 **i18n Roadmap & UI Localization**: [Open i18n Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n)
- 🌱 **Good First Issues**: [Browse Good First Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)
- 🤝 **Contribution & Privacy Rules**: [CONTRIBUTING.md](CONTRIBUTING.md)

<details>
<summary><b>Technical Reference, Architecture, License & Attributions (Developers & AI Agents)</b></summary>

- **AI-Readable Index & Onboarding**: [llms.txt](llms.txt) · [docs/INSTALL_WITH_AI.md](docs/INSTALL_WITH_AI.md)
- **Protocol & Schema**: [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) · [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)
- **Shortcut Source & Generator**: [source/build_shortcut.py](source/build_shortcut.py) · [source/AI饮食记录.xml](source/AI饮食记录.xml)
- **Offline Test Suite (51 tests)**: [tests/](tests/) (plist validation, UTF-16 offsets, `WorkflowKit` `WFDateFieldParameterState` checks, WAL state machine, historical date & recovery tests)
- **Release & Governance**: [release-manifest.json](release-manifest.json) · [CHANGELOG.md](CHANGELOG.md) · [AGENTS.md](AGENTS.md)
- **License**: [MIT License](LICENSE)
- **Third-Party Attributions**:
  - Federico Viticci / MacStories — [Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin) (MIT License), referenced for plist conventions and external validation/signing tools;
  - PrajwalSood — [OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync) (GPL-2.0 License), referenced for Shortcuts HealthKit and URL Scheme patterns (zero GPL code or artifacts copied).

</details>
