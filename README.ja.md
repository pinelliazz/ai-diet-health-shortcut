🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 AI食事記録

[![Release](https://img.shields.io/badge/Release-v1.2.3-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
[![Install with AI](https://img.shields.io/badge/Install%20with%20AI-Guide-blueviolet)](docs/INSTALL_WITH_AI.md)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**減量や体調管理のために食事を記録したいのに、毎日のカロリー計算が面倒になっていませんか？**

食事の写真を撮るか食べたものを伝えるだけで、ChatGPT・Gemini・Claude がカロリーと三大栄養素を推定し、無料・オープンソースの iPhone ショートカットからそのまま **Apple ヘルスケア**へ記録できます。

食品データベースを一つずつ検索したり、手計算したり、有料の食事管理アプリを追加契約したりする必要はありません。

> **正確性・免責に関するご案内**: 栄養数値は AI による推定値であり、検査機関の精密測定ではありません。本ツールは減量効果や医療上の成果を保証するものではありません。保存前には必ず iPhone 画面で内容を確認し、ご自身で確定してください。ショートカット自体は完全無料・オープンソースですが、利用する AI サービス側のプランや回数制限が適用される場合があります。  
> **UI 言語について（`v1.2.3`）**: 現バージョンの iPhone ショートカット内部の表示・ボタンは **簡体字中国語**のままです。下の [中国語 UI 対照表](#53-中国語ショートカット-ui-対照表v123) をご覧いただくか、[多言語 UI ロードマップ](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n) から翻訳にご協力ください。

---

## 1. インストール方法を選ぶ

一般の iPhone ユーザーは Python・Git・CLI などの開発ツールを**一切不要**です。使いやすい方法から始められます。

### A. iPhone に直接インストール（一般ユーザーにおすすめ）

- **⬇️ GitHub Release 直接ダウンロード（`v1.2.3`）**: [`AI-Diet-Health-Shortcut-v1.2.3.shortcut` をダウンロード](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) — iPhone の **Safari** で開いて保存し、ファイルをタップして「**ショートカットを追加**」を押します。**手動で名前を変更しなくても**「**AI-Diet-Health-Shortcut-v1.2.3**」として取り込まれます。
- **🇨🇳 中国語表示名版（任意・同一ファイル）**: 中国語名「**AI饮食记录 v1.2.3**」のまま取り込みたい場合は、タグ直リンク [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut)（または Mac からの AirDrop）をご利用ください。どちらもバイナリは同一で `Shortcuts/AI饮食记录/records/` 台帳を共有します。
- **☁️ Apple iCloud 共有リンク**: *検証待ち。* 実機検証済みの `v1.2.3` から作成した公式 `icloud.com/shortcuts/...` リンクは、個人データ等が含まれないことを独立検証したうえで後日ここへ追加します。

### B. AI と一緒にインストール（AI ユーザーにおすすめ）

下のプロンプトを **ChatGPT・Gemini・Claude・Codex・Antigravity** にそのまま貼り付けてください：

```text
https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/INSTALL_WITH_AI.md を読んで、日本語で iPhone ショートカット「AI饮食记录」のインストールと初期設定を手順どおり案内してください。最初は Apple ヘルスケアに書き込まない dry_run プレビューテストから始めてください。
```

- **通常のチャット AI（ChatGPT・Gemini・Claude）**: ガイドと日本語設定手順を読み取り、iPhone への導入・AI 設定・安全なゼロ書き込みテスト（`dry_run`）まで順番に案内します。
- **PC 操作やターミナル権限のある Agent（Codex・Antigravity など）**: 公式 Release ファイルのダウンロードや SHA-256 検証、ローカル設定ファイルの準備まで支援できます。ただし **iPhone 上での「ショートカットを追加」、Apple ヘルスケア権限の許可、書き込み確定**は必ずユーザーご自身の操作が必要です。
- *（AI が GitHub の URL を開けない場合は、下の「[オフライン代替プロンプト](#オフライン代替ai-が-github-リンクを開けない場合)」をご利用ください。）*

### C. 手動インストール

- **📦 公式 Release ページ**: [GitHub Release `v1.2.3`](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
- **🔒 検証済み SHA-256**: `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`
- 詳しいインポート手順と初回権限については、下の「[手動インストールと初回権限の詳細](#52-手動インストールと初回権限の詳細)」をご覧ください。

---

## 2. 3 ステップ クイックスタート

1. **導入＆安全プレビュー（30 秒）**: iPhone に `AI-Diet-Health-Shortcut-v1.2.3`（または `AI饮食记录 v1.2.3`）を追加し、まず [書き込みゼロの `dry_run` テスト](#ステップ-2まずは書き込みゼロのプレビューを試す) を実行します（Apple ヘルスケアには一切保存されません）。
2. **AI アシスタントを設定**: 下の [クイック設定](#クイック設定どのチャットでもすぐ開始)、[永続設定](#永続設定毎日の記録におすすめ)、または [オフライン代替](#オフライン代替ai-が-github-リンクを開けない場合) から選びます。
3. **撮影・コピー・確定**: 食事の写真や説明を AI に送る → 返ってきた栄養 JSON をコピー → iPhone のショートカットをタップ → 確認して書き込みを確定。

---

## 3. 実際の使用イメージ

```text
[1. 食事の写真・テキストを送る]  ──►  [2. AI がカロリーと三大栄養素を推定]
                                               │
                               （コピーして v1.2.3 を実行）
                                               ▼
[4. Apple ヘルスケアに保存]     ◄──  [3. 内容を確認して書き込みを確定]
```

> **🎬 実機 iPhone デモ動画・GIF 枠（準備中）**  
> プライバシー情報を含まないテスト用データを使い、食事写真 → コピー → プレビュー確認 → Apple ヘルスケア反映までの実機操作 GIF／動画を後日ここへ掲載予定です。*（架空やシミュレーションの画面は掲載しません。）*

---

## 4. 主な機能

- 📸 **写真または文章で食事を伝えるだけ** — 食材リストを一つずつ検索する手間を省けます。
- 🔥 **4 つの主要栄養指標を記録**: 摂取エネルギー（`kcal`）、タンパク質（`g`）、炭水化物（`g`）、総脂質（`g`）。
- 🍎 **Apple ヘルスケアへ直接書き込み**: `v1.2.2` の過去日日付バグ（[#11](https://github.com/pinelliazz/ai-diet-health-shortcut/issues/11)）を修正。バージョン名表示・`YYYY-MM-DD` による過去日バックフィルの正確な日付保存・重複スキップを iPhone 実機で確認済みです（タイムゾーン付き完全 ISO 時刻および複数日混在バッチは 51 件のオフライン自動テストのみ実施・実機未検証）。
- 📅 **1 日まとめ入力＆過去日の補完に対応**: 1 回で最大 50 食まで一括登録でき、`YYYY-MM-DD` の指定だけで過去日も正確に補えます。
- 🛡️ **重複インポート防止＆中断リカバリ**: 食事ごとにローカル台帳を保存し、同じ食事の再実行を自動スキップ。途中中断時も安全に再開できます。
- 🔓 **無料・オープンソース・サーバー不要**: ショートカット本体は外部通信も Apple ヘルスケア読み取りも一切行いません。
- 🤖 **主要 AI に対応**: ChatGPT・Gemini・Claude など JSON を出力できる AI ならどれでも使えます。

---

## 5. AI 設定・手動インストール・中国語 UI 対照表・FAQ

### 5.1 AI アシスタントの 3 つの設定方法

#### クイック設定（どのチャットでもすぐ開始）
ChatGPT・Gemini・Claude に次の文を貼り付けてください：

```text
https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/instructions/PROJECT_INSTRUCTIONS.ja.md と https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.en.md を読み、これから私が送る食事の写真や説明に対してルールどおりに JSON を生成してください。
```

> **ご注意**: 多くの AI アプリでは、通常のチャットスレッドは新しい会話へ指示を引き継ぎません。毎日の記録には下の「永続設定」をおすすめします。

#### 永続設定（毎日の記録におすすめ）
**ChatGPT プロジェクト**・**Gemini Gem**・**Claude プロジェクト**を使う場合：
1. [docs/instructions/PROJECT_INSTRUCTIONS.ja.md](docs/instructions/PROJECT_INSTRUCTIONS.ja.md) を開き、プロンプト部分をプロジェクト／カスタム指示に貼り付けます。
2. [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md)（原文中国語: [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)）をプロジェクトの参照ファイルとして添付します。
3. 以後はその専用スペースに写真を送るだけで、ルールと ID 形式が一貫して保たれます。

#### オフライン代替（AI が GitHub リンクを開けない場合）
お使いの AI が外部 URL を読み込めない場合は、下を開いてそのままコピーして貼り付けてください：

<details>
<summary><b>クリックして完全版オフライン手順をコピー（日本語）</b></summary>

```text
私が実際に食べた食事内容に基づき、iPhone ショートカット「AI饮食记录」シリーズ（例：`AI-Diet-Health-Shortcut-v1.2.3` または `AI饮食记录 v1.2.3`）用の JSON を生成してください。以下のルールを厳守してください。

日付ルール
- 私が指定した現地のカレンダー日付を基準にしてください（同じ会話内で確定している日付がその食事にも当てはまる場合は再利用可能です）。「今日」「昨日」とだけ述べており確実な現地日付の根拠がない場合は、先に YYYY-MM-DD を確認してください。複数日のまとめでは各食事ごとの元の暦日を保持してください。
- デフォルトでは YYYY-MM-DD のみを出力してください。タイムゾーン付きの完全な ISO 8601 タイムスタンプを出力するのは、私が明確な時刻とタイムゾーンを伝えた場合のみです。不明な食事時刻は推測しないでください。

栄養素の推定ルール
- 実際に食べた食事のみを記録してください。すでに Apple ヘルスケアや他のアプリで手動登録済みの食事は除外してください。
- 摂取エネルギー calories (kcal)、タンパク質 protein (g)、炭水化物 carbs (g)、総脂質 fat (g) を出力してください。食材と量から妥当に推定し、数値に大きく影響する不明点があれば簡潔に指摘してください。推定に十分な情報がない場合は先に質問してください。0 は根拠がある場合のみ使用してください。
- 4 項目はすべて有限の非負 JSON 数値とし、1 レコード内の合計は必ず 0 より大きくしてください。上限は calories: 10000、protein: 500、carbs: 1500、fat: 500 です。

出力形式ルール
- 先に短い要約を示し、続けてコピーしやすい 1 つの JSON コードブロックを出力してください。トップレベルは整数 "version": 1 と 1〜50 件の "records" 配列（食事ごとに分割）で構成してください。
- 各レコードの必須キーは id, datetime, calories, protein, carbs, fat です。表示用ラベルとして任意で meal と food を追加できます。キー名と単位は変更しないでください。
- 同じ食事を再計算する場合は同じ id を維持してください。新規作成時は YYYYMMDD-<meal_slug>-<2桁連番>（例: 20250115-lunch-01）を使用し、<meal_slug> は breakfast, lunch, dinner, snack, supper, drink のいずれかにしてください。同一バッチ内で ID は重複させないでください。
- 通常の記録時は dry_run と debug_timing を省略してください。私がプレビュー試用を求めた場合のみ、トップレベルに "dry_run": true を付けてください。
- JSON 出力後、iPhone 上で内容を確認して書き込みを実行するよう案内してください。私から実行完了の報告がない限り、「Apple ヘルスケアに書き込み済み」と断定しないでください。
```

</details>

---

### 5.2 手動インストールと初回権限の詳細

#### ステップ 1：iPhone への取り込み
1. iPhone の **Safari** で [AI-Diet-Health-Shortcut-v1.2.3.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) を開いて保存するか（`AI-Diet-Health-Shortcut-v1.2.3` として追加）、タグ直リンク [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut) / Mac からの AirDrop（`AI饮食记录 v1.2.3` として追加）をご利用ください。どちらも名前変更の手間は不要です。
2. *（任意・Mac での確認）* `shasum -a 256 AI-Diet-Health-Shortcut-v1.2.3.shortcut` を実行し、`c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887` と一致することを確認します。
3. ファイルをタップして「**ショートカットを追加**」を選びます（ホーム画面やアクションボタンへの配置も便利です）。
4. **`v1.2.2` など旧バージョンから更新する場合**：`v1.2.3` はバージョン番号付きで共存できます。ファイル App 内の `Shortcuts/AI饮食记录/records/` フォルダは削除しないでください。履歴台帳を残すことで重複防止がそのまま引き継がれます。

#### ステップ 2：まずは書き込みゼロのプレビューを試す
下のテスト用 JSON をコピーして「**AI-Diet-Health-Shortcut-v1.2.3**」（または「**AI饮食记录 v1.2.3**」）をタップしてください：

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

クリップボード貼り付けの確認が出たら許可し、数値を確かめたら「**完成预览**」（プレビュー完了）をタップします。「**预览完成**」と表示されれば、Apple ヘルスケアや台帳を一切変更せずに完了です。

#### ステップ 3：初回の実記録と権限ダイアログ
初めて実際の食事を書き込み、「**确认写入 Apple 健康**」を押したときだけ：
- 「ファイル」App（`Shortcuts/AI饮食记录/records/`）への保存確認が 1 回表示されます；
- Apple ヘルスケアの 4 項目（摂取エネルギー・タンパク質・炭水化物・総脂質）について、**項目ごとに初回書き込み権限**の確認が表示されます。一度許可すれば次回以降はスムーズに動きます。

---

### 5.3 中国語ショートカット UI 対照表（`v1.2.3`）

ショートカット本体の多言語化が完了するまでは、iPhone の画面に表示されるボタンをこちらで確認できます：

| 画面表示（中国語） | 日本語の意味 | 表示される場面 |
|---|---|---|
| `确认写入 Apple 健康` | **Apple ヘルスケアへ書き込みを確定** | メイン確認メニュー（書き込み＋台帳保存） |
| `查看明细` | **詳細を見る** | 食事ごとの内訳をスクロール表示 |
| `取消` | **キャンセル** | 何も書き込まず終了 |
| `完成预览` | **プレビューを終了** | `dry_run: true` を書き込みゼロで終了 |
| `预览完成` | **プレビュー完了** | テスト完了時の案内 |
| `无需写入（已跳过或阻止）` | **書き込み不要（スキップまたはブロック）** | 重複データ・競合・破損で除外された場合 |
| `饮食记录完成` | **食事記録完了** | 書き込み正常終了後のサマリー |
| `查看完整结果` / `完成` | **全結果を見る** / **完了** | 4 件以上の一括登録後の終了メニュー |
| `待确认` | **確認待ち**（`pending` WAL 状態） | 書き込み直前に記録される中間状態 |
| `稍后处理` | **あとで処理する** | 中断リカバリ時に状態を変えず一旦停止 |
| `待确认项已写，只补其余` | **確認待ち項目は保存済み・残りだけ補完** | ヘルスケア側で確認済みのとき選択 |
| `待确认项未写，一起补写` | **確認待ち項目は未保存・まとめて再書き込み** | ヘルスケア側に未反映のとき選択 |

---

### 5.4 よくある質問（FAQ）

<details>
<summary><b>初回に項目ごとの確認が何度も出て、さらに「読み取り」スイッチが表示されるのはなぜですか？</b></summary>

iOS ショートカットでは、初めて書き込む HealthKit データ型ごとにシステムが初回許可を求め、標準仕様として「読み取り」「書き込み」の両方のトグルが表示されます。実際のソース [source/AI饮食记录.xml](source/AI饮食记录.xml) には **Apple ヘルスケアの読み取りアクションは一切含まれていません**（自動テストで禁止検証済み）。

</details>

<details>
<summary><b>同じ食事をうっかり 2 回取り込んでしまったらどうなりますか？</b></summary>

`id`・日付・栄養数値が同じであれば「**AI饮食记录**」が自動スキップし、二重計上を防ぎます。同じ `id` で数値や日付が変わっている場合は競合として安全にブロックします。  
**注意**：本ショートカットは Apple ヘルスケアを読み取らないため、ヘルスケアや他アプリで手動入力した食事は AI に除外を伝えてください。

</details>

<details>
<summary><b>間違えて登録した栄養数値をショートカットから消せますか？</b></summary>

いいえ。Apple ヘルスケアへの書き込みは累積であり、削除アクションはありません。誤って登録した場合は、**ヘルスケア App → ブラウズ → 栄養** から該当項目を開き、「**すべてのデータを表示**」から手動で削除してください。

</details>

<details>
<summary><b>書き込み途中でショートカットが落ちたり中断されたりした場合は？</b></summary>

ローカル台帳は**削除せず**、同じ JSON でもう一度「**AI饮食记录**」を実行してください。まずヘルスケア App 内で「`待确认`」状態の項目が保存されているか確認し、「`待确认项已写，只补其余`」または「`待确认项未写，一起补写`」、判断できないときは「`稍后处理`」を選びます。

</details>

<details>
<summary><b>初回ファイル保存の許可画面に、貼り付けた JSON テキストが表示されたのはなぜですか？</b></summary>

クリップボード由来のデータを保存するとき、iOS の Content Attribution（出典表示）仕様により初回のみ入力元が表示されます。実際に保存されるのは `Shortcuts/AI饮食记录/records/<id>.json` の構造化台帳のみです。

</details>

---

## 6. プライバシー・セキュリティ・既知の制限

3 つのデータ境界を分けて理解してください：

1. **利用する AI サービス**: ChatGPT・Gemini・Claude などに送信する食事写真・文章は、各 AI 事業者の利用規約とプライバシーポリシーに従って処理されます。
2. **本ショートカット（`AI饮食记录`）**: iPhone ローカルのみで完結し、**外部通信ゼロ・Apple ヘルスケア読み取りゼロ**で、あなたの確定操作後に 4 項目のみを書き込みます。
3. **ローカルファイルと同期**: 台帳は「ファイル」App の `Shortcuts/AI饮食记录/records/` に保存されます。端末で iCloud Drive やヘルスケアの iCloud 同期を有効にしている場合は、ご自身の Apple アカウント設定に従って同期されます。

**既知の制限と検証状況（`v1.2.3`）**: ショートカット本体の画面文言は現在簡体字中国語です。重複スキップ時の案内文の改善（Issue `#7`）を予定しています。**タイムゾーン付きの完全な ISO 時刻および複数日をまたぐ混合バッチは 51 件のオフライン自動テストのみ通過しており、iPhone 実機でのテストは未完了です**。詳しくは [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md) をご覧ください。

---

## 7. コミュニティへの参加と技術ドキュメント

翻訳チェック、実機 iOS ロケール検証、重複通知メッセージの改善、ショートカット本体 UI の多言語化など、あらゆる言語・立場からの貢献を歓迎しています。

- 🌍 **多言語 UI ロードマップ**: [i18n Issues 一覧](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n)
- 🌱 **初心者向け Issue**: [Good First Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)
- 🤝 **コントリビュート・プライバシー規約**: [CONTRIBUTING.md](CONTRIBUTING.md)

<details>
<summary><b>開発者・AI Agent 向け技術リファレンス（ソース・プロトコル・テスト・ライセンス）</b></summary>

- **AI 向けインデックス＆導入ガイド**: [llms.txt](llms.txt) · [docs/INSTALL_WITH_AI.md](docs/INSTALL_WITH_AI.md)
- **通信プロトコル**: [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md) · [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)
- **ソース・ジェネレータ**: [source/build_shortcut.py](source/build_shortcut.py) · [source/AI饮食记录.xml](source/AI饮食记录.xml)
- **オフライン自動テスト（51 件）**: [tests/](tests/)
- **リリース検証・規約**: [release-manifest.json](release-manifest.json) · [CHANGELOG.md](CHANGELOG.md) · [AGENTS.md](AGENTS.md)
- **ライセンス**: [MIT License](LICENSE)
- **サードパーティ謝辞**:
  - Federico Viticci / MacStories — [Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin)（MIT License）
  - PrajwalSood — [OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync)（GPL-2.0 License、設計パターンの参照のみ。コードやショートカット成果物は一切複製していません）

</details>
