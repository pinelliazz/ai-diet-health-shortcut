🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 AI Diet Health Shortcut (`AI饮食记录`)

[![Release](https://img.shields.io/badge/Release-v1.2.2-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Privacy](https://img.shields.io/badge/Shortcut-Local--First%20%7C%20Zero%20Server-success)](#8-privacy--known-limitations)

**Trying to lose weight but tired of tracking every calorie?**

Snap a photo. Let AI estimate your nutrition. Log it to Apple Health with an iPhone Shortcut.

No tedious food database searches, no manual macro math, and no extra diet-app subscriptions.

**Make logging every meal a little simpler.**

### ✨ Core Features

- 📸 **Snap a photo or describe your meal** — let an AI assistant estimate calories and macros.
- 🔥 **Logs four core nutrients**: Dietary Energy (`kcal`), Protein (`g`), Carbohydrates (`g`), and Total Fat (`g`).
- 🍎 **Writes straight to Apple Health via iPhone Shortcuts** (verified on a real iPhone for preview, HealthKit writes, and duplicate skipping).
- 📅 **Supports full-day batch imports & historical backfilling** — pass just `YYYY-MM-DD` and the Shortcut fills in local runtime `HH:mm:ss`.
- 🛡️ **Automatic duplicate protection & crash recovery** via a per-meal local ledger and 5-save merged write-ahead log (WAL).
- 🔓 **Free, open source, and zero extra servers** — the Shortcut itself makes zero network requests and zero Apple Health reads.
- 🤖 **Works with ChatGPT, Gemini, Claude**, or any AI assistant that can follow the JSON prompt.

> **Honesty & Accuracy Notice**: Nutrition numbers come from AI estimates, not laboratory measurements. This tool is a personal logging helper and **makes no weight-loss or health promises**. Copying the JSON and confirming the write in Shortcuts remain manual steps (not hands-free sync). While this Shortcut is free and open source, your chosen AI provider may charge subscription or API fees.

---

## 1. Why This Exists

When trying to lose fat, build muscle, or track daily intake, the hardest part is rarely motivation — it is **friction**:

- Traditional trackers force you to search ingredients one by one, guess portion weights, and enter restaurant or home-cooked meals item by item;
- Many apps lock basic macros behind subscriptions or store your eating history on third-party servers;
- Multimodal AI is already great at estimating a plate of food from a photo or short note, and Apple's built-in **Shortcuts** app can write structured values directly into **Apple Health**.

---

## 2. How the Workflow Works

```text
[Meal photo or short description]
        │
        ▼
[ChatGPT / Gemini / Claude]  ──► Outputs compact JSON (6 required fields per meal)
        │
        ▼  (Copy JSON, then tap「AI饮食记录」Shortcut on iPhone)
[Local Validation & Ledger Pre-Check]
  ├─ Validates JSON schema, finite non-negative numbers, limits, and calendar dates
  ├─ Checks local ledger (skips identical completed IDs; blocks modified same-ID entries)
  └─ Shows compact summary (tap「查看明细」for details, then「确认写入 Apple 健康」or「完成预览」)
        │
        ▼
[Apple Health (Dietary Energy / Protein / Carbs / Total Fat)] + [Files Ledger records/<id>.json]
```

---

## 3. Download Official Release (`v1.2.2`)

> `v1.2.2` has passed real-iPhone verification for zero-write preview (`dry_run`), Apple Health writing, and duplicate-import skipping.

- **📦 GitHub Release Page (Recommended)**: [AI饮食记录 v1.2.2 Release](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
- **⬇️ Direct Shortcut Download**: [ai-diet-health-shortcut-v1.2.2.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/ai-diet-health-shortcut-v1.2.2.shortcut) *(imports into Shortcuts as「**AI饮食记录**」)*
- **🔒 Verified SHA-256**:
  ```text
  9d189e91c4e24437ea05a60c144e1963440657f223bba23f132f56bc35657569
  ```
  Verify on Mac with `shasum -a 256 'ai-diet-health-shortcut-v1.2.2.shortcut'` against [release-manifest.json](release-manifest.json).

---

## 4. iPhone Installation & Safe First Trial

### 4.1 Install on iPhone
1. Open the **GitHub Release page** or tap the **direct download** ([ai-diet-health-shortcut-v1.2.2.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/ai-diet-health-shortcut-v1.2.2.shortcut)) in iPhone Safari (if a preview opens, choose Download), or download on a Mac and AirDrop it to your iPhone.
2. Open the downloaded file from the **Files** app (or AirDrop prompt) and tap **Add Shortcut**.
3. Optional convenience: pin it to your Home Screen, Control Center, or Action Button.

### 4.2 Run a Zero-Write Preview First
Copy the synthetic JSON below (keep `"dry_run": true`) and run「**AI饮食记录**」in the Shortcuts app:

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

1. If iOS asks whether to allow pasting from the Clipboard, allow it.
2. Check the date and four nutrients on screen, then tap「**完成预览**」(*Finish Preview*). When「**预览完成**」appears, neither Apple Health nor the local ledger was modified.

---

## 5. AI Assistant Setup

Compatible with **ChatGPT, Gemini, Claude**, and any AI client supporting custom instructions:

1. Open [docs/instructions/PROJECT_INSTRUCTIONS.en.md](docs/instructions/PROJECT_INSTRUCTIONS.en.md) (see the top bar there for all 6 languages) and copy the prompt block.
2. Paste it into a dedicated Project, Gem, or Custom Instructions in your AI assistant.
3. If your client supports knowledge files, attach [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) (canonical Chinese spec: [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)) so field rules stay consistent across sessions.

---

## 6. Daily Workflow & Shortcut UI Translation Guide

> **Current UI Language Note**: In `v1.2.2`, the Shortcut's on-screen prompts and buttons are still in **Simplified Chinese** (`AI饮食记录`). Full UI localization is tracked in our [i18n Roadmap](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n). Until then, use the quick reference table below!

### Everyday Steps
1. **Ask your AI**: Send a meal photo or food description (mention the local calendar date if backfilling a past day).
2. **Copy JSON**: Copy the JSON block generated by the AI (`dry_run` and `debug_timing` are omitted in normal logging).
3. **Run the Shortcut**: Tap「**AI饮食记录**」on your iPhone. Supports single meals, multi-meal batches (up to 50 records), and `YYYY-MM-DD` date-only entries.
4. **Confirm & Save**: Check the date and totals (tap「**查看明细**」for per-meal details if needed), then tap「**确认写入 Apple 健康**」.
5. **First-Time Permissions**: On your first real write, iOS will prompt once to allow saving ledger files in Files and writing each of the four Apple Health categories.

### Chinese UI Reference Table (`v1.2.2`)

| Shortcut Text (iPhone Screen) | English Meaning | When Shown |
|---|---|---|
| `确认写入 Apple 健康` | **Confirm Write to Apple Health** | Main confirmation menu (logs samples & saves ledger) |
| `查看明细` | **View Details** | Expands scrollable per-meal breakdown |
| `取消` | **Cancel** | Aborts with zero writes |
| `完成预览` | **Finish Preview** | Exits a `dry_run: true` preview with zero writes |
| `预览完成` | **Preview Complete** | Shown after preview finishes cleanly |
| `无需写入（已跳过或阻止）` | **No Write Needed (Skipped or Blocked)** | All items were duplicates, conflicts, or corrupt |
| `饮食记录完成` | **Meal Logging Complete** | Final summary after HealthKit writes finish |
| `查看完整结果` / `完成` | **View Full Results** / **Done** | Final report menu for batches > 3 meals |
| `待确认` | **Pending** (`pending` WAL state) | Nutrient recorded as pending right before HealthKit write |
| `稍后处理` | **Handle Later** | Recovery menu: pause safely without overwriting `pending` |
| `待确认项已写，只补其余` | **Pending Already Logged — Write Remaining Only** | Recovery menu: after verifying `pending` exists in Apple Health |
| `待确认项未写，一起补写` | **Pending Not Logged — Rewrite Pending & Remaining** | Recovery menu: after verifying `pending` is absent in Apple Health |

---

## 7. Frequently Asked Questions

<details>
<summary><b>Q1: Why does iOS show both "Read" and "Write" toggles in the Health permission sheet?</b></summary>

That dual-toggle sheet is Apple's standard Shortcuts permission UI whenever a shortcut interacts with HealthKit types. Inside [source/AI饮食记录.xml](source/AI饮食记录.xml), there are **zero Health read actions** (`Find Health Samples` / `Get Details` are prohibited and tested against in `tests/`).

</details>

<details>
<summary><b>Q2: Why did the Files save permission prompt display my pasted meal JSON?</b></summary>

iOS Shortcuts tracks Content Attribution when data originates from the Clipboard and displays the input origin in the first-run save disclosure. The actual file saved under `Shortcuts/AI饮食记录/records/<id>.json` is only the structured WAL ledger JSON (ID, timestamp, optional label, fingerprint, and nutrient states).

</details>

<details>
<summary><b>Q3: What happens if I accidentally import the same meal twice?</b></summary>

If the meal keeps the same `id` and matching timestamp/macros, the Shortcut automatically skips it so calories are not doubled. If the timestamp or nutrient numbers changed under the same `id`, it blocks the write as a conflict.  
**Important**: Because this Shortcut does not read Apple Health, meals you logged manually inside the Health app or another tracker are **not** in its ledger — ask your AI to skip those meals so Apple Health does not sum them twice.

</details>

<details>
<summary><b>Q4: What if the run is interrupted mid-write?</b></summary>

Do not delete your ledger. Re-run the Shortcut with the same JSON. Any nutrient in `待确认` (`pending`) state must first be checked inside **Apple Health → Browse → Nutrition**, then select「待确认项已写，只补其余」,「待确认项未写，一起补写」, or「稍后处理」if unsure.

</details>

---

## 8. Privacy & Known Limitations

Keep the three data boundaries in mind:

1. **Upstream AI Provider**: Meal photos and text you send to ChatGPT, Gemini, or Claude are processed by that service under its own terms and privacy policy.
2. **This Shortcut (`AI饮食记录`)**: Runs entirely locally on your iPhone. It makes **zero network requests** and performs **zero Apple Health reads**.
3. **Storage & Device Sync**: WAL ledger files live in iOS Files (`Shortcuts/AI饮食记录/records/`). If iCloud Drive (or another File Provider) and Apple Health iCloud sync are enabled on your device, those files and Health samples follow your system sync settings.

See [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md) for concurrency TOCTOU bounds, recovery guarantees, and upcoming UX polish items (such as clearer duplicate-skip copy).

---

## 9. Architecture, Development, License & Attributions

- **Repository Layout**:
  - [source/build_shortcut.py](source/build_shortcut.py) & [source/AI饮食记录.xml](source/AI饮食记录.xml): clean-room Python generator and unsigned plist XML
  - [tests/](tests/): 45 offline automated tests covering plist validity, UTF-16 offsets, `WorkflowKit` deserialization, WAL states, and recovery edge cases
  - [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) / [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md): bilingual JSON `version: 1` spec & `v2` fingerprint rules
  - [CHANGELOG.md](CHANGELOG.md): release history
  - [AGENTS.md](AGENTS.md): contributor/agent workflow, verification gates, safe public sync, and i18n maintenance rules
  - [CONTRIBUTING.md](CONTRIBUTING.md): community contribution & privacy guidelines
  - [release-manifest.json](release-manifest.json): SHA-256 verification manifest
- **License**: Released under the [MIT License](LICENSE).
- **Third-Party Attributions**:
  - Federico Viticci / MacStories — [Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin) (MIT License), referenced for plist conventions and external validation/signing tools;
  - PrajwalSood — [OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync) (GPL-2.0 License), referenced for Shortcuts HealthKit and URL Scheme patterns (none of its source code or shortcut artifacts are distributed here).

---

## 10. Contributors Welcome

We warmly welcome users and contributors from every language and region! Whether you want to polish translations, improve onboarding docs, report how the Shortcut behaves on your iOS version/locale, or help design native multi-language Shortcut UI support:

- 🌍 **Internationalization Roadmap**: Documentation & AI prompts are available in 6 languages; native Shortcut UI localization is next. Check the [i18n Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n) to review the roadmap or claim a language.
- 🌱 **Good First Issues**: Translation reviews, permission/install walkthrough improvements, duplicate-prompt copy refinements, and iOS compatibility feedback — browse [good first issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
- 📖 **Read First**: Please check [CONTRIBUTING.md](CONTRIBUTING.md) for issue claiming, PR workflow, offline testing, and strict privacy rules.
