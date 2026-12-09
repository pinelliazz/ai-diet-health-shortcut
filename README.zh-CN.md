🌐 **Languages**: [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Norsk Bokmål](README.nb.md)

# 🍎 AI饮食记录

[![Release](https://img.shields.io/badge/Release-v1.2.3-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
[![Install with AI](https://img.shields.io/badge/AI%20%E5%AE%89%E8%A3%85%E6%8C%87%E5%8D%97-Guide-blueviolet)](docs/INSTALL_WITH_AI.md)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**想减脂或控制营养摄入，却嫌每天记录热量太麻烦？**

拍一张照片或打字说一下吃了什么，让 ChatGPT、Gemini 或 Claude 估算热量与三大营养素，再通过免费开源的 iPhone 快捷指令一键写入 **Apple 健康**。

不用逐个搜索食物库，不用自己算宏量营养素，也无需再订阅额外的饮食记录软件。

> **真实性与准确性声明**：营养数值来自 AI 估算，而非实验室精确测量；本工具仅作个人饮食记录辅助，**不作任何减脂或健康效果承诺**。每次写入 Apple 健康前均由你在 iPhone 上亲手核对确认；快捷指令本身免费开源，你所使用的上游 AI 服务可能受其自身套餐或额度限制。

---

## 1. 选择安装方式

普通 iPhone 用户**无需**安装 Python、Git 或任何开发工具，按下面最顺手的方式直接开始即可。

### A. iPhone 直接安装（普通用户推荐）

- **⬇️ GitHub Release 英文名安装包（`v1.2.3`）**：[点击下载 `AI-Diet-Health-Shortcut-v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut) —— 用 iPhone **Safari** 打开下载后点「**添加快捷指令**」，**直接导入为「`AI-Diet-Health-Shortcut-v1.2.3`」**，无需手动重命名。
- **🇨🇳 中文名称安装包（可选，文件哈希完全一致）**：若希望快捷指令库里**直接显示「`AI饮食记录 v1.2.3`」而免去改名**，请在 iPhone Safari 打开标签直链 [下载 `AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut)（或从 Mac 隔空投送 AirDrop）。两种名称功能完全一致，均共享 `Shortcuts/AI饮食记录/records/` 账本。
- **☁️ Apple iCloud 快捷指令一键分享链接**：*待创建与核验。* 基于已通过核心真机验收的 `v1.2.3` 生成并完成无私人数据核验后，将同步补充官方 `icloud.com/shortcuts/...` 链接。

### B. 让 AI 帮你安装（AI 用户推荐）

直接复制下面这段提示词发给 **ChatGPT、Gemini、Claude、Codex 或 Antigravity**：

```text
请先阅读 https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/docs/INSTALL_WITH_AI.md，并用简体中文一步步引导我在 iPhone 上安装和配置「AI饮食记录」快捷指令，先完成一次不会写入 Apple 健康的 dry_run 安全预览测试。
```

- **普通聊天助手（ChatGPT、Gemini、Claude）**：会读取公开安装指南和中文配置指令，带你把快捷指令装进 iPhone、配置饮食记录助手，并生成一份零写入预览测试。
- **具备电脑控制或终端权限的 Agent（Codex、Antigravity 等）**：还可以帮你下载官方安装包、核验 SHA-256 并整理本地配置文本；但**在 iPhone 上点「添加快捷指令」、授予 Apple 健康写入权限、以及最后确认写入**，始终需要你亲自点击确认。
- *（如果你的 AI 无法直接打开 GitHub 链接，请使用下方「[离线备用指令](#离线备用当-ai-无法打开-github-链接时)」。）*

### C. 手动安装

- **📦 GitHub Release 页面**：[查看 `v1.2.3` 正式发布页](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.3)
- **🔒 官方校验 SHA-256**：`c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`
- 详细导入、首次预览与授权步骤见下文「[手动安装与首次授权详情](#52-手动安装与首次授权详情)」。

---

## 2. 三步快速上手

1. **安装并先跑一次零写入预览（30 秒）**：把「**AI饮食记录 v1.2.3**」（或「**AI-Diet-Health-Shortcut-v1.2.3**」）装进 iPhone 后，先用下方 [预览测试样例](#第二步先跑一次零写入预览测试) 试跑一次 —— **不会向 Apple 健康写入任何数据**。
2. **配置你的 AI 助手**：在下方任选 [快速方式](#快速方式当前对话直接开用)、[持久方式](#持久方式适合每天长期记录) 或 [离线备用指令](#离线备用当-ai-无法打开-github-链接时)。
3. **拍照、复制、确认写入**：把食物照片或描述发给 AI → 复制它生成的营养卡片 → 点击 iPhone 上的快捷指令 → 核对后点「**确认写入 Apple 健康**」。

---

## 3. 实际使用演示

```text
[1. 拍餐食照片 / 简单描述]  ──►  [2. AI 估算热量、蛋白、碳水、脂肪]
                                              │
                                 （复制内容，运行 v1.2.3 快捷指令）
                                              ▼
[4. 写入 Apple 健康]       ◄──  [3. iPhone 弹窗核对并点确认写入]
```

> **🎬 真实 iPhone 录屏演示预留位**  
> 后续将使用不含个人隐私信息的测试餐食录制真实 iPhone 操作流程（拍照估算 → 复制 → 预览确认 → Apple 健康结果），经隐私检查后补充为 GIF / 视频展示。*（本仓库绝不使用伪造或模拟的真机画面。）*

---

## 4. 核心功能

- 📸 **拍照或描述饮食**，直接交给 AI 估算营养，省去逐个搜索食材库和算克数的麻烦。
- 🔥 **自动记录四项核心指标**：膳食能量（`kcal`）、蛋白质（`g`）、碳水化合物（`g`）和总脂肪（`g`）。
- 🍎 **直接写入 Apple 健康**：`v1.2.3` 已修复 `v1.2.2` 历史补录日期缺陷（[#11](https://github.com/pinelliazz/ai-diet-health-shortcut/issues/11)），并在真实 iPhone 完成**版本号识别、原 ID 仅日期历史补录归属目标历史日期、四项营养样本与热量增量核对、历史重复导入拦截**验收（带时区完整 ISO 时间戳与跨日期混合批量已通过 51 项离线测试，待真机实测）。
- 📅 **支持全天批量导入与历史补录**：一次最多导入 50 餐；漏记的昨天/前天只提供 `YYYY-MM-DD` 也能精准补录到目标日历日。
- 🛡️ **防重复导入与中断恢复**：每餐本地落盘账本，误粘同一顿饭自动跳过不翻倍；中途中断也能对照恢复不丢进度。
- 🔓 **免费开源、零额外服务器**：快捷指令本地运行，**0 网络请求、0 读取 Apple 健康数据**。
- 🤖 **兼容主流 AI 助手**：ChatGPT、Gemini、Claude 等支持文本/识图的助手都能使用。

---

## 5. AI 配置、手动安装与常见问题

### 5.1 三种 AI 配置方式

#### 快速方式（当前对话直接开用）
把下面这段复制发给 ChatGPT、Gemini 或 Claude：

```text
请先阅读 https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/PROJECT_INSTRUCTIONS.md 和 https://raw.githubusercontent.com/pinelliazz/ai-diet-health-shortcut/main/NUTRITION_PROTOCOL.md，之后我发饮食照片或描述时，严格按这两份规则生成 JSON。
```

> **提示**：普通聊天窗口在很多 AI 应用里**未必具备跨新对话持久记忆能力**；如果每天长期记录，建议使用下方的「持久方式」。

#### 持久方式（适合每天长期记录）
如果你使用 **ChatGPT Projects**、**Gemini Gems** 或 **Claude Projects**：
1. 打开 [PROJECT_INSTRUCTIONS.md](PROJECT_INSTRUCTIONS.md)，复制指令代码块粘贴到项目指令 / 自定义说明中；
2. 把 [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md) 上传或添加到该项目的知识库文件区；
3. 以后每次在这个专属项目里发餐食照片，就会长期保持稳定格式与防重复 ID 规则。

#### 离线备用（当 AI 无法打开 GitHub 链接时）
如果你的 AI 客户端无法访问网页链接，点开下面折叠框，把完整规则直接复制发给 AI 即可：

<details>
<summary><b>点击展开并复制完整离线指令（简体中文）</b></summary>

```text
根据我实际吃过的食物生成用于「AI饮食记录」系列快捷指令（如 AI饮食记录 v1.2.3 或 AI-Diet-Health-Shortcut-v1.2.3）的 JSON。请按以下规则处理。

日期
- 以我提供的当地日历日期为准。可以使用同一对话中仍适用于这顿饭的明确日期。若我只说今天或昨天，而你没有可靠的当地日期依据，请先确认 YYYY-MM-DD。跨天汇总时为每餐保留原日期。
- 默认输出 YYYY-MM-DD。只有我已提供明确时刻和时区时，才输出带时区的 ISO 8601 时间戳。省略未知的进餐时间。

营养估算
- 只记录已吃的餐食。已通过 Apple 健康或其他应用录入的餐食请跳过。
- 输出膳食能量 calories（kcal）、蛋白质 protein（g）、碳水化合物 carbs（g）、脂肪 fat（g）。依据食物和份量做合理估算，简短指出会明显影响结果的未知信息。若信息不足以估算，先询问我。仅在有依据时填 0。
- 这四项用非负有限 JSON 数字表示。每条记录合计必须大于零。calories 上限 10000，protein 和 fat 上限 500，carbs 上限 1500。

输出
- 先给简短摘要，再给一个可直接复制的 JSON 代码块。顶层对象包含整数 "version": 1 和 "records" 数组，数组包含 1 到 50 条，按餐分开。
- 每条必填 id、datetime、calories、protein、carbs、fat。可附 meal 和 food 作为简短的展示标签。保持键名和单位一致。
- 同一餐沿用同一 id。首次记录使用 YYYYMMDD-餐别-两位序号，例如 20250115-lunch-01。餐别使用 breakfast、lunch、dinner、snack、supper 或 drink。同批次内每餐使用不同 ID。
- 日常输出省略 dry_run 和 debug_timing。只有我要求试用预览时，才添加顶层 "dry_run": true。
- 输出 JSON 后提示我在 iPhone 上核对并确认写入。只有我告知运行成功后，才能说数据已写入 Apple 健康。
```

</details>

---

### 5.2 手动安装与首次授权详情

#### 第一步：导入 iPhone 快捷指令
1. 在 iPhone **Safari** 打开英文版直链 [AI-Diet-Health-Shortcut-v1.2.3.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.3/AI-Diet-Health-Shortcut-v1.2.3.shortcut)（导入后显示为「**AI-Diet-Health-Shortcut-v1.2.3**」），或打开中文文件名直链 [`AI饮食记录 v1.2.3.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/raw/v1.2.3/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95%20v1.2.3.shortcut) / 从 Mac 隔空投送 AirDrop（导入后直接显示为「**AI饮食记录 v1.2.3**」，无需手动改名）。
2. *（可选 Mac 校验）* 在终端运行 `shasum -a 256 AI-Diet-Health-Shortcut-v1.2.3.shortcut`（或中文文件名包），确认结果为 `c85cc4e57b165f84eb5ca853dd0f75773c7c8c56eb067de466c21fa48f178887`。
3. 点击下载后的文件并选择「**添加快捷指令**」。（可选添加到主屏幕、控制中心或操作按钮。）
4. **从 `v1.2.2` 等旧版本升级**：`v1.2.3` 自带版本号，可与旧版安全共存；**不要删除**文件 App 里的 `Shortcuts/AI饮食记录/records/` 文件夹，保留历史账本即可无缝延续防重复记录保护。

#### 第二步：先跑一次零写入预览测试
复制下面的合成测试内容，点一下「**AI饮食记录 v1.2.3**」（或「**AI-Diet-Health-Shortcut-v1.2.3**」）：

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

若系统询问是否允许粘贴剪贴板，点「允许」；核对数值后点击「**完成预览**」，看到「**预览完成**」即表示安全通过，Apple 健康与本地账本均无任何新增。

#### 第三步：首次正式写入与系统授权
第一次写入真实餐食并点击「**确认写入 Apple 健康**」时：
- iOS 会弹出一次文件保存确认（允许存入 `Shortcuts/AI饮食记录/records/`）；
- iOS 会按营养类别**逐项弹出**首次 Apple 健康授权（膳食能量、蛋白质、碳水化合物、总脂肪）。首次逐项授权完成后，之后日常记录就不会反复打扰。

---

### 5.3 常见问题 FAQ

<details>
<summary><b>为什么首次使用时要逐项弹出多个权限，而且弹窗里同时显示「读取权限」和「写入权限」？</b></summary>

iOS 快捷指令针对不同的 HealthKit 营养类型会在首次写入时分别弹出系统授权框，且该系统授权模板会同时展示「读取」和「写入」开关。实际源码 [source/AI饮食记录.xml](source/AI饮食记录.xml) 中**没有任何 Apple 健康读取动作**（自动化测试已强制校验）。

</details>

<details>
<summary><b>如果不小心把同一顿饭重复导入两次会怎样？</b></summary>

只要这顿饭的 `id`、日期和营养数值没有变化，「**AI饮食记录**」会自动跳过，不会把热量翻倍。若同一 `id` 的数值或时间改了，则会按冲突拦截。  
**注意**：由于快捷指令不读取 Apple 健康，你在「健康」App 或其他软件里手动记过的餐食不会出现在本账本里，需要让 AI 自动跳过这些餐食。

</details>

<details>
<summary><b>记错热量了能通过快捷指令撤回或修改吗？</b></summary>

快捷指令只负责写入，不能删除 Apple 健康样本。若确实写错，请打开 **Apple 健康 → 浏览 → 营养**（点进膳食能量、蛋白质等具体条目 → **显示所有数据**）手动左滑删除错录条目即可。

</details>

<details>
<summary><b>写入到一半闪退或误点中止怎么办？</b></summary>

**千万不要删除账本文件**，直接用同一份 JSON 重新运行「**AI饮食记录**」。先去 Apple 健康里核对处于「`待确认`」状态的那一项是否已经写入，再按提示选择「`待确认项已写，只补其余`」或「`待确认项未写，一起补写`」；拿不准时先选「`稍后处理`」。

</details>

<details>
<summary><b>为什么第一次保存文件授权弹窗里会显示我刚才粘贴的 JSON 内容？</b></summary>

这是 iOS 快捷指令的内容来源归属（Content Attribution）安全提示：只要数据来自剪贴板，首次保存文件弹窗就会附带展示剪贴板来源信息。实际写入文件的只有结构化的 `Shortcuts/AI饮食记录/records/<id>.json` 账本记录。

</details>

---

## 6. 隐私、安全与已知限制

请清楚区分三条数据边界：

1. **上游 AI 服务商**：你发给 ChatGPT、Gemini 或 Claude 的食物照片与文字，由对应 AI 平台按其各自服务条款与隐私政策处理。
2. **本快捷指令（`AI饮食记录`）**：完全在你的 iPhone 本地运行，**0 网络请求、0 读取 Apple 健康**，仅在你点击确认后写入 4 项营养数据。
3. **本地文件与系统同步**：每餐防重账本保存在「文件」App 的 `Shortcuts/AI饮食记录/records/`；如果手机开启了 iCloud 云盘与 Apple 健康 iCloud 同步，则会跟随你的系统设置同步。

**当前已知限制与验收边界（`v1.2.3`）**：快捷指令本身界面文案目前仍为简体中文；重复导入时的快速退出提示文案将在后续 UX 优化中改得更直观（Issue `#7`）；Apple 健康数值按多来源累计；**带明确时区的完整 ISO 时间戳写入与跨多日期混合批量导入目前仅通过 51 项离线测试，尚未完成真实 iPhone 实测**。完整实测状态、并发复查与恢复细节见 [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md)。

---

## 7. 社区贡献与技术文档

欢迎来自不同语言和背景的开发者与普通用户一起完善这个项目：无论是补充多语言快捷指令界面、优化重复拦截提示文案、还是反馈不同 iOS 版本与地区格式测试情况都很欢迎！

- 🌍 **多语言与界面国际化路线图**：[查看 i18n Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3Ai18n)
- 🌱 **新手友好任务**：[浏览 Good First Issues](https://github.com/pinelliazz/ai-diet-health-shortcut/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)
- 🤝 **参与规范与隐私红线**：[CONTRIBUTING.md](CONTRIBUTING.md)

<details>
<summary><b>开发者与 AI Agent 技术资料索引（源码、协议、测试与开源归属）</b></summary>

- **AI 可读索引与安装指南**：[llms.txt](llms.txt) · [docs/INSTALL_WITH_AI.md](docs/INSTALL_WITH_AI.md)
- **通信协议与指纹规则**：[NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md) · [NUTRITION_PROTOCOL.en.md](NUTRITION_PROTOCOL.en.md)
- **快捷指令源码与构建器**：[source/build_shortcut.py](source/build_shortcut.py) · [source/AI饮食记录.xml](source/AI饮食记录.xml)
- **离线自动化测试（51 项）**：[tests/](tests/)（包含 plist 校验、UTF-16 偏移、WorkflowKit `WFDateFieldParameterState` 反序列化、WAL 状态机、历史日期与恢复测试）
- **发布清单与开发规范**：[release-manifest.json](release-manifest.json) · [CHANGELOG.md](CHANGELOG.md) · [AGENTS.md](AGENTS.md)
- **开源协议**：[MIT License](LICENSE)
- **第三方致谢**：
  - Federico Viticci / MacStories — [Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin)（MIT License），参考其 plist 结构规范与外部校验/签名工具链；
  - PrajwalSood — [OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync)（GPL-2.0 License），参考其快捷指令 HealthKit 写入与 URL Scheme 模式（本仓库未拷贝任何 GPL 源码或快捷指令文件）。

</details>
