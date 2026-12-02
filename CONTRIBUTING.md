# Contributing to AI Diet Health Shortcut

Thank you for your interest in contributing to **AI Diet Health Shortcut (`AI饮食记录`)**! Whether you are improving translations, reporting iOS compatibility across locales, refining user-facing prompts, or working on Shortcut localization architecture, contributions from the community are warmly welcome.

---

## 1. Claiming an Issue

1. Browse the [open Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues), especially those labeled:
   - [`good first issue`](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) — self-contained documentation, review, or UX text improvements.
   - [`i18n`](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n) / [`localization`](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Alocalization) — multi-language documentation and the Shortcut UI localization roadmap.
   - [`help wanted`](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22).
2. Leave a short comment on the issue before starting substantial work so effort is not duplicated.
3. For larger architectural changes (such as the unified Shortcut UI localization architecture), align on the design in the issue thread before editing `source/build_shortcut.py`.

---

## 2. Submitting a Pull Request

1. Fork this repository and create a focused branch from `main` (for example, `docs/ja-review` or `fix/duplicate-prompt-ux`).
2. Keep pull requests focused on one clear topic and reference the related issue number (e.g. `Refs #...`).
3. Do not manually edit generated `.xml` or `.shortcut` files without regenerating through `source/build_shortcut.py`; documentation-only PRs should leave `source/` and `AI饮食记录.shortcut` untouched.
4. Before opening the PR, run all automated checks (Section 4) and verify all relative Markdown links.

---

## 3. Contributing a New Language or Improving Translations

- **Canonical source of truth**: The Simplified Chinese documents (`README.zh-CN.md`, `PROJECT_INSTRUCTIONS.md`, `NUTRITION_PROTOCOL.md`) are the canonical factual baseline for behavior, limits, and architecture.
- **Natural phrasing & official terminology**: Translate for clarity and everyday readability rather than literal word-by-word translation. Use official regional Apple Health, Shortcuts, and nutrient names (e.g., `Dietary Energy`, `摂取エネルギー`, `Nahrungsenergie`, `Énergie alimentaire`, `Kostholdsenergi`).
- **Keep protocol invariants intact**: Never translate or rename JSON keys (`version`, `records`, `id`, `datetime`, `calories`, `protein`, `carbs`, `fat`, `meal`, `food`, `dry_run`, `debug_timing`), meal slugs (`breakfast`, `lunch`, `dinner`, `snack`, `supper`, `drink`), numeric bounds (`10000`, `500`, `1500`), or download SHA-256 hashes.
- **Keep synthetic examples**: Keep synthetic IDs and meals (such as `sample-preview-01` and `20250115-lunch-01`).
- **Navigation links**: When adding a new language README or instruction file, update the top language switcher bar across the sibling files so every file stays cross-linked.
- **Current UI note**: Until the Shortcut UI itself is localized, non-Chinese READMEs must note that the v1.2.2 Shortcut menus are currently in Chinese and keep an accurate menu translation table.

---

## 4. Running Automated Tests

All tests run locally offline using Python 3.10+ on macOS (without touching Apple Health or any user files):

```bash
SHORTCUTS_PLAYGROUND_VALIDATOR=/path/to/validate_shortcut.py \
  python3 -m unittest discover -s tests -p "test_*.py" -v
```

> Replace `/path/to/validate_shortcut.py` with the location of the Shortcuts Playground 1.2.1 `validate_shortcut.py` script on your Mac. The suite validates plist structure, UTF-16 token offsets, numeric type coercion, `WorkflowKit` parameter deserialization, manifest hashes, WAL state machines, and recovery edge cases.

---

## 5. Protecting Privacy & Using Synthetic Data Only

- **No personal data**: Never commit real meal descriptions, real health logs, runtime ledgers (`records/*.json`), personal screenshots, notification popups, API keys, or personal email addresses.
- **Use GitHub noreply email**: We recommend configuring a GitHub noreply address in commits rather than exposing a private email.
- **No local paths**: Never hardcode machine-specific paths (such as `/Users/<name>/...`) in scripts, tests, or documentation; use `Path(__file__)`, environment variables, or repository-relative paths.
- **Synthetic test data only**: Add fixtures only under `tests/fixtures/` using clearly synthetic identifiers and values (for instance `sample-preview-01` or `20250115-lunch-01`), with `dry_run: true` for preview samples.

---

## 6. Extra Review for Core Logic Changes

Any pull request that modifies:
- Apple Health (`HealthKit`) sample types, units, or write parameters,
- deduplication keys or `v2`/legacy fingerprint canonicalization,
- WAL ledger state transitions (`pending`, `done`, `zero`, `not_started`, `completed`), or
- concurrency re-checks and interruption recovery flows

requires **both**:
1. Complete passing runs of the expanded offline test suite (`tests/test_suite.py` and `tests/test_recovery_xml.py`) including macOS `WorkflowKit` checks, **and**
2. Explicit real-iPhone verification (dry-run preview, actual Apple Health write, and duplicate skip) documented honestly in the PR description before release.

Remember our honesty rule (see [AGENTS.md](AGENTS.md)): `plutil`, validator passes, macOS signing, and Python simulator tests never count as "verified on a real iPhone".
