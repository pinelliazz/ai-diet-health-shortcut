🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 AI食事記録（`AI饮食记录`）

[![Release](https://img.shields.io/badge/Release-v1.2.2-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Privacy](https://img.shields.io/badge/Shortcut-Local--First%20%7C%20Zero%20Server-success)](#8-プライバシー保護と既知の制限)

**減量したいのに、毎日のカロリー計算や記録が面倒で続いていませんか？**

食事の写真を撮って AI にカロリーと栄養素を推定してもらい、iPhone の「ショートカット」で **Apple ヘルスケア**へそのまま記録できます。

食品データベースを一つひとつ検索したり、電卓で栄養量を計算したり、月額課金の食事管理アプリを追加契約したりする必要はありません。

**毎回の食事記録を、もう少しシンプルに。**

### ✨ 主な機能

- 📸 **写真やメモから AI が栄養素を推定**。
- 🔥 **4 つの主要栄養指標**（摂取エネルギー `kcal`・タンパク質 `g`・炭水化物 `g`・総脂質 `g`）を Apple ヘルスケアへ書き込み。
- 🍎 **iPhone 実機で動作確認済み**（ゼロ書き込みプレビュー・本書き込み・重複スキップ）。
- 📅 **1 日分の一括インポートと過去日の追記に対応**（`YYYY-MM-DD` のみを渡すと実行時のローカル時刻を自動補完）。
- 🛡️ **重複登録を自動ブロック＆中断時の安全リカバリ**（1 食ごとのローカル台帳＋5 回マージ WAL 保護）。
- 🔓 **完全無料・オープンソース・追加サーバー不要**（ショートカット自体は外部通信ゼロ・ヘルスケア読み取りゼロ）。
- 🤖 **ChatGPT、Gemini、Claude** など、指定の JSON を出力できる AI アシスタントに対応。

> **ご注意（事実に基づく表示）**：栄養数値は AI による妥当な推定値であり、厳密な実測値ではありません。本ツールは食事記録の補助を目的としており、**減量効果や健康上の成果を保証するものではありません**。JSON のコピーおよびショートカット上での確認・実行は手動操作が必要です。ショートカット本体は無料・オープンソースですが、ご利用の AI サービスによっては料金が発生する場合があります。

---

## 1. 解決したい課題

ボディメイクや体重管理において食事記録が途切れる最大の原因は、多くの場合「意志の弱さ」ではなく**入力の手間**です：

- 従来のアプリでは料理名や食材を 1 品ずつ検索し、グラム数を換算し続ける手間がかかります；
- 有料プランへの課金や、食事ログをクラウドサーバーに預けることに抵抗がある場合もあります；
- マルチモーダル AI に「料理の識別と栄養推定」を任せ、iPhone 標準の **ショートカット** App で **Apple ヘルスケア** に安全に記録できれば、ずっと気軽に続けられます。

---

## 2. 全体の流れ

```text
[食事の写真・テキストメモ]
        │
        ▼
[ChatGPT / Gemini などの AI]  ──► 必須 6 項目を含む標準 JSON を出力
        │
        ▼  (JSON をコピーし、iPhone でショートカット「AI饮食记录」を実行)
[ローカル検証 & 台帳プリチェック]
  ├─ JSON 構文・非負数値・上限値・暦日の妥当性をチェック
  ├─ ローカル台帳を照合（登録済みかつ同内容ならスキップ／同 ID で値変更時はブロック）
  └─ コンパクトな確認画面を表示（「查看明细」で詳細確認 →「确认写入 Apple 健康」または「完成预览」）
        │
        ▼
[Apple ヘルスケア（摂取エネルギー / タンパク質 / 炭水化物 / 総脂質）] + [ファイル台帳 records/<id>.json]
```

---

## 3. 正式版ダウンロード（`v1.2.2`）

> `v1.2.2` は iPhone 実機にて**ゼロ書き込みプレビュー・Apple ヘルスケア本書き込み・重複スキップ**の動作確認が完了しています。

- **📦 GitHub Release ページ（推奨）**：[AI饮食记录 v1.2.2 Release](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
- **⬇️ 直接ダウンロード**：[ai-diet-health-shortcut-v1.2.2.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/ai-diet-health-shortcut-v1.2.2.shortcut) *（iPhone に取り込むとショートカット名は「**AI饮食记录**」になります）*
- **🔒 公式 SHA-256 ハッシュ**：
  ```text
  9d189e91c4e24437ea05a60c144e1963440657f223bba23f132f56bc35657569
  ```
  Mac では `shasum -a 256 'ai-diet-health-shortcut-v1.2.2.shortcut'` で [release-manifest.json](release-manifest.json) の記載値と一致するか検証できます。

---

## 4. iPhone へのインストールと安全なプレビュー試用

### 4.1 インストール手順
1. iPhone の Safari で上の **GitHub Release ページ** または **直接リンク**（[ai-diet-health-shortcut-v1.2.2.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/ai-diet-health-shortcut-v1.2.2.shortcut)）を開いてダウンロードします（プレビューが表示された場合は「ダウンロード」を選択してください）。Mac でダウンロードして AirDrop で送ることもできます。
2. 「ファイル」App または AirDrop の案内からファイルを開き、「**ショートカットを追加**」をタップします。
3. ホーム画面、コントロールセンター、またはアクションボタンに登録しておくと、コピー後 1 タップで起動できます。

### 4.2 まずはゼロ書き込みプレビューで確認
下の合成テスト用 JSON（`"dry_run": true` を含む）をコピーし、「ショートカット」App から「**AI饮食记录**」を実行してください：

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

1. クリップボードからのペースト許可を求められたら「許可」を選びます。
2. 日付と 4 つの栄養値が表示されたら「**完成预览**」（プレビュー完了）をタップします。「**预览完成**」と表示されれば、**Apple ヘルスケアにも台帳にも一切書き込まれずに**テスト完了です。

---

## 5. AI アシスタント設定

**ChatGPT・Gemini・Claude** など、システム指示に対応した AI サービスで利用できます：

1. [docs/instructions/PROJECT_INSTRUCTIONS.ja.md](docs/instructions/PROJECT_INSTRUCTIONS.ja.md) を開き、プロンプト全体をコピーします。
2. お使いの AI アシスタントのカスタム指示や専用プロジェクト（ChatGPT Projects / Gemini Gems 等）に貼り付けます。
3. 参照ファイルを添付できる場合は、[NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md)（原文仕様：[NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)）もあわせて登録すると安定します。

---

## 6. 日常の記録フローと中国語 UI 対照表

> **現在の画面言語について**：`v1.2.2` のショートカット操作メニューおよびメッセージ表示は **簡体字中国語** のままです（UI 自体の多言語化は [i18n ロードマップ](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n) にて計画中です）。操作時は以下の対照表をご参照ください。

### 毎日の使い方
1. **AI に送る**：食事の写真や説明を送信します（過去日の場合は現地の日付も添えてください）。
2. **JSON をコピー**：AI が出力した JSON コードブロックをコピーします（通常時は `dry_run` と `debug_timing` を含めません）。
3. **ショートカットを実行**：iPhone 上で「**AI饮食记录**」をタップします。1 食単位・1 日分まとめ（最大 50 件）・`YYYY-MM-DD` 形式の日付のみ指定に対応しています。
4. **確認して書き込み**：日付と合計値を確認し（必要に応じて「**查看明细**」で各食の内訳を表示）、「**确认写入 Apple 健康**」をタップします。
5. **初回アクセス許可**：初回本書き込み時に、「ファイル」への台帳保存許可および 4 つの「Apple ヘルスケア」項目の許可ダイアログが表示されます（一度許可すれば次回以降は原則不要です）。

### 中国語メニュー対照表（`v1.2.2`）

| iPhone 画面の表示（中国語） | 日本語の意味 | 表示タイミング |
|---|---|---|
| `确认写入 Apple 健康` | **Apple ヘルスケアへ書き込みを確定** | メイン確認メニュー |
| `查看明细` | **詳細を確認** | 食事ごとの内訳をスクロール表示 |
| `取消` | **キャンセル** | 何も書き込まず終了 |
| `完成预览` | **プレビューを完了** | `dry_run: true` 時に書き込みなしで終了 |
| `预览完成` | **プレビュー完了** | プレビュー終了通知 |
| `无需写入（已跳过或阻止）` | **書き込み不要（スキップまたはブロック）** | すべて重複済み・競合・破損時 |
| `饮食记录完成` | **食事記録完了** | ヘルスケア書き込み後の結果画面 |
| `查看完整结果` / `完成` | **全結果を表示** / **完了** | 4 件以上のバッチ処理後のメニュー |
| `待确认` | **要確認**（WAL `pending` 状態） | ヘルスケア書き込み直前に一時記録された状態 |
| `稍后处理` | **後で対処** | 復旧メニュー：`pending` を上書きせず安全に中断 |
| `待确认项已写，只补其余` | **要確認項目は記録済み・残りのみ追記** | ヘルスケアアプリで書き込み済みを確認した場合 |
| `待确认项未写，一起补写` | **要確認項目は未記録・まとめて再書き込み** | ヘルスケアアプリで未書き込みを確認した場合 |

---

## 7. よくある質問（FAQ）

<details>
<summary><b>Q1：ヘルスケア権限画面に「読み取り」と「書き込み」の両方が表示されるのはなぜですか？</b></summary>

iOS「ショートカット」が HealthKit 項目を扱う際にシステム標準で両方のトグルを表示する仕様によるものです。[source/AI饮食记录.xml](source/AI饮食记录.xml) 内には**ヘルスケアデータの読み取りアクションは一切含まれていません**。

</details>

<details>
<summary><b>Q2：ファイル保存の許可画面にコピーした JSON 原文が表示されることがあります。</b></summary>

クリップボード由来データの引き継ぎ元を示す iOS ショートカットの Content Attribution（出所表示）通知です。実際に `Shortcuts/AI饮食记录/records/<id>.json` へ保存されるのは台帳用 JSON（ID・日時・任意ラベル・フィンガープリント・書き込み状態）のみです。

</details>

<details>
<summary><b>Q3：同じ食事を誤って 2 回実行するとカロリーが 2 倍になりますか？</b></summary>

同じ `id`・日時・栄養値であれば台帳により**自動スキップ**され、2 倍にはなりません。同じ `id` で日時や数値が変わっている場合は競合としてブロックされます。  
**注意**：本ショートカットはヘルスケアを読み取らないため、「ヘルスケア」App や他アプリで直接手入力した食事は台帳に存在しません。二重加算を防ぐため、手入力済みの食事は AI に再生成させないでください。

</details>

<details>
<summary><b>Q4：書き込み途中で画面ロックやエラーにより中断した場合はどうすればよいですか？</b></summary>

台帳ファイルは削除せず、同じ JSON でもう一度ショートカットを実行してください。復旧メニューで `待确认`（pending）と表示された項目について「ヘルスケア」App 内で実際の登録有無を確認し、状況に合わせて選択してください。

</details>

---

## 8. プライバシー保護と既知の制限

データ処理の境界は次の 3 層に分かれます：

1. **AI アシスタント側**：あなたが送信した食事写真・テキストは、選択した AI サービス（ChatGPT / Gemini 等）の規約・プライバシーポリシーに従って処理されます。
2. **本ショートカット本体**：JSON 取得後の検証・台帳照合・Apple ヘルスケア登録はすべて iPhone 端末内で完結し、**ネットワーク通信およびヘルスケア読み取りは一切行いません**。
3. **ファイル保存・同期**：台帳は「ファイル」App 内の `Shortcuts/AI饮食记录/records/` に保存されます。端末で iCloud Drive 等や Apple ヘルスケアの同期を有効にしている場合、OS・ファイルプロバイダ側の設定に従って同期されます。

同時実行時のごく短い競合ウィンドウや重複スキップ文言の改善予定など、技術上の制約は [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md) をご覧ください。

---

## 9. 技術構成・開発ガイド・ライセンス・謝辞

- **主要ファイル**：
  - [source/build_shortcut.py](source/build_shortcut.py) / [source/AI饮食记录.xml](source/AI饮食记录.xml)：クリーンルーム実装のジェネレータと未署名 Plist XML
  - [tests/](tests/)：静的構造監査・`WorkflowKit` デシリアライズ・WAL / 復旧 / 競合を検証する 45 件の自動テスト
  - [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) / [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)：英中バイリンガル JSON `version: 1` 仕様書
  - [CHANGELOG.md](CHANGELOG.md) ・ [AGENTS.md](AGENTS.md) ・ [CONTRIBUTING.md](CONTRIBUTING.md) ・ [release-manifest.json](release-manifest.json)
- **ライセンス**：[MIT License](LICENSE)
- **謝辞**：
  - Federico Viticci / MacStories 氏による [Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin)（MIT License）：Plist 規約と静的バリデーション・署名ツールの参考にさせていただきました。
  - PrajwalSood 氏による [OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync)（GPL-2.0 License）：ショートカットにおける HealthKit および URL スキーム連携パターンの参考にさせていただきました（本リポジトリに同プロジェクトのソースやショートカットファイルは含まれていません）。

---

## 10. コントリビューション歓迎（Contributors Welcome）

世界中のユーザー・開発者の皆様からのご参加をお待ちしています！

- 🌍 **多言語対応ロードマップ**：ドキュメントと AI 指示は 6 言語に対応済みで、次のステップとしてショートカット UI 自体の多言語化（日本語を含む）を計画しています。ぜひ [i18n Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n) をご覧ください。
- 🌱 **初めての方でも参加しやすいタスク**：各言語ドキュメントの自然な表現レビュー、初回導入ガイドの改善、重複スキップ文言の改善、各種 iOS バージョン・言語環境でのフィードバックなどは [good first issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) にまとめています。
- 📖 **ガイドライン**：Issue の引き受け手順、テスト実行方法、合成データおよびプライバシー厳守ルールについては [CONTRIBUTING.md](CONTRIBUTING.md) をご確認ください。
