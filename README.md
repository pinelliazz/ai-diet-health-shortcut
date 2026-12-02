# 🍎 AI饮食记录

[![Release](https://img.shields.io/badge/Release-v1.2.2-brightgreen)](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
[![Platform](https://img.shields.io/badge/Platform-iOS%20Shortcuts-007AFF)](https://support.apple.com/guide/shortcuts/welcome/ios)
[![Apple Health](https://img.shields.io/badge/Integration-Apple%20Health-FF2D55)](https://www.apple.com/ios/health/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Privacy](https://img.shields.io/badge/Shortcut-Local--First%20%7C%20Zero%20Server-success)](#8-隐私保护与已知限制)

[中文说明](#-ai饮食记录) | [English Overview](#english-overview)

---

**想减脂，却嫌每天记录热量太麻烦？**

拍一张照片，让 AI 帮你估算热量和营养，再通过 iPhone 快捷指令写入 Apple 健康。

不用逐个搜索食物，不用手动计算营养，也无需额外订阅饮食记录软件。

**让每一餐的记录，都变得简单一点。**

### ✨ 核心功能

- 📸 **拍照或描述饮食**，交给 AI 估算营养。
- 🔥 **记录热量、蛋白质、碳水和脂肪**四项核心营养指标。
- 🍎 **通过 iPhone 快捷指令写入 Apple 健康**（已通过 iPhone 真机预览、正式写入与重复导入验收）。
- 📅 **支持全天批量导入与历史补录**，只传日期即可自动补全运行时的本地时分秒。
- 🛡️ **自动防止重复导入，支持异常中断恢复**（逐餐本地账本 + 5 次合并 WAL 状态保护）。
- 🔓 **免费开源，快捷指令无需额外服务器**，零主动网络请求、零健康读取动作。
- 🤖 **兼容 ChatGPT、Gemini 等**任意能够按指令生成标准 JSON 的 AI 助手。

> **重要声明**：营养数据来源于你所选用 AI 助手的合理估算，而非实验室精确测量；本工具仅用于辅助日常饮食数据记录，**不承诺任何减脂或健康效果**。使用过程中需要你手动复制 JSON 并运行快捷指令核对确认，并非全自动无感同步。

---

## 1. 为什么做这个工具

日常减脂、健身或控制体重时，坚持记录饮食最大的阻碍往往不是「不想记」，而是**操作门槛太高**：

- 传统食物库需要逐项搜菜名、换算克重、自己凑近似条目，中餐或外食一顿要翻好几分钟；
- 许多饮食 App 绑定会员订阅或云端账号，健康数据留在第三方服务器；
- 其实你只需要把「识别食物与估算宏量」交给多模态 AI，再由 iPhone 原生快捷指令把结构化结果稳妥写进 **Apple 健康**。

---

## 2. 完整流程一览

```text
[拍食物照片 / 文字描述]
        │
        ▼
[ChatGPT / Gemini 等 AI 助手]  ──► 生成仅含 6 项必填字段的标准 JSON
        │
        ▼  (手动复制 JSON，在 iPhone 点击运行「AI饮食记录」)
[快捷指令本地校验 & 账本预检]
  ├─ 校验 JSON 结构、数值上限与日期合法性
  ├─ 对比本地去重账本（已完成且一致直接跳过；同 ID 内容变更拦截）
  └─ 弹出简洁确认页（可先「查看明细」再「确认写入 Apple 健康」或「完成预览」）
        │
        ▼
[Apple 健康（膳食能量 / 蛋白质 / 碳水 / 总脂肪）] + [本地账本 records/<id>.json]
```

---

## 3. 正式版下载（v1.2.2）

> 当前版本 `v1.2.2` 已通过 iPhone 真机**零写入预览、正式写入 Apple 健康与重复导入去重**验收，可放心安装使用。

- **📦 GitHub Release 页面（推荐）**：[AI饮食记录 v1.2.2 Release](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2)
- **⬇️ 快捷指令直链下载**：[AI饮食记录.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95.shortcut)
- **🔒 官方校验 SHA-256**：
  ```text
  9d189e91c4e24437ea05a60c144e1963440657f223bba23f132f56bc35657569
  ```
  下载后可在 Mac 终端运行 `shasum -a 256 'AI饮食记录.shortcut'` 核对文件完整性；所有构建产物哈希均记录于 [release-manifest.json](release-manifest.json)。

---

## 4. iPhone 安装与首次试用（含零写入预览）

### 4.1 安装到 iPhone
1. 在 iPhone Safari 打开上方 **GitHub Release 页面**或点击**直链下载** [AI饮食记录.shortcut](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95.shortcut)（若网页弹出预览，请选择「下载」）；也可以先下载到 Mac 再通过隔空投送（AirDrop）发送到 iPhone。
2. 在「文件」App 或隔空投送弹窗中轻点该文件，选择「**添加快捷指令**」。
3. 建议将该快捷指令添加到主屏幕、控制中心或 iPhone 操作按钮，日常一餐仅需复制后点一下即可。

### 4.2 先做一次安全预览（不写入任何健康数据）
复制下面这段合成测试 JSON（保留其中的 `"dry_run": true`），打开「快捷指令」App 运行「**AI饮食记录**」：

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

1. 如果 iPhone 询问是否允许从剪贴板粘贴，选择「允许」（可在快捷指令设置中按需调整）。
2. 在确认菜单中核对日期与四项营养数值，点击「**完成预览**」。看到「预览测试完成（未写入健康）」即表示解析与预览流程正常，**Apple 健康与本地账本均无新增写入**。

---

## 5. AI 助手配置教程

本工具兼容 **ChatGPT、Gemini、Claude** 等任意能够遵守输出指令的多模态 AI 助手：

1. 打开仓库中的 [PROJECT_INSTRUCTIONS.md](PROJECT_INSTRUCTIONS.md)，复制其中的项目指令正文。
2. 在你的 AI 助手新建一个专属对话或 Project / Gem，将上述内容粘贴到**系统指令 / Project Instructions**。
3. 如使用支持上传参考文档的客户端（如 ChatGPT Projects），建议同时上传 [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md) 作为项目知识文件，以提升字段格式稳定性。

> 快捷指令本身**完全免费开源**；但你选用的 AI 助手服务（如付费会员或 API 额度）可能由对应服务商收取费用。

---

## 6. 日常记录完整操作

1. **喂给 AI**：向已配置好指令的 AI 发送食物照片或饮食描述，如果补录往日餐食请一并说明当地日期（如「昨天中午吃了……」）。
2. **复制 JSON**：点击 AI 回复代码块右上角的「复制」（日常正式记录时，AI 默认**不输出** `dry_run` 与 `debug_timing`）。
3. **运行快捷指令**：点击桌面的「**AI饮食记录**」。
   - 支持单餐导入，也支持一次生成早/中/晚等多餐批量数组（单批最多 50 条）。
   - 支持仅传 `YYYY-MM-DD` 日期：写入时快捷指令自动拼装当前运行时刻的本地时分秒作为统计时间戳。
4. **核对并写入**：检查主确认界面的日期与四项汇总营养值（3 餐以上也可先点「**查看明细**」展开逐餐明细），确认无误后点击「**确认写入 Apple 健康**」。
5. **首次权限授权**：首次正式写入时，iPhone 会弹出「文件保存」授权以及按指标逐项确认的「Apple 健康」权限面板（授权一次后长期生效）。

---

## 7. 常见问题 (FAQ)

<details>
<summary><b>Q1：为什么健康权限弹窗同时显示「读取权限」和「写入权限」？快捷指令会读取我的健康数据吗？</b></summary>

不会。快捷指令源码中**没有任何读取 Apple 健康的动作**，所有写入动作均为单向写入（膳食能量、蛋白质、碳水化合物、总脂肪）。同时展示「读取」和「写入」开关是 iOS 快捷指令访问 HealthKit 时的系统默认授权面板样式。

</details>

<details>
<summary><b>Q2：为什么文件保存授权弹窗里有时会显示我刚刚复制的饮食 JSON？</b></summary>

这是 iOS 快捷指令的数据溯源（Content Attribution）隐私提示：由于输入源来自剪贴板，系统在首次授权文件保存时会提示数据血缘来源。实际保存到 `Shortcuts/AI饮食记录/records/<id>.json` 的是结构化账本状态文件（含 ID、时间、标签、指纹与写入状态），并非原始输入。

</details>

<details>
<summary><b>Q3：同一顿饭重复估算或误点了两次快捷指令，热量会翻倍吗？</b></summary>

只要保留相同的 `id`，**不会翻倍**。快捷指令先核对本地账本：若同一 `id` 已完成写入且日期与四项营养一致，会自动跳过；若同一 `id` 的日期或营养数值发生变化，会弹出冲突阻止。  
**注意**：由于本快捷指令不读取 Apple 健康，你在「健康」App 或其他第三方 App 里手工录入的数据不在本账本中，**请勿再让 AI 生成同一餐食以免重复累计**（Apple 健康对 4 项营养均按累计相加统计）。

</details>

<details>
<summary><b>Q4：写入一半意外中断（如锁屏、切走 App 或权限被拒）怎么办？</b></summary>

不用删账本。用同一份 JSON 再次运行快捷指令，中断恢复菜单会明确标出中断前处于 `pending`（「待确认」）的营养项。请先打开「Apple 健康 → 浏览 → 营养」查看该项是否已经落入：
- 已写入：选「待确认项已写，只补其余」；
- 未写入：选「待确认项未写，一起补写」；
- 拿不准：选「稍后处理」。

</details>

---

## 8. 隐私保护与已知限制

请清晰区分整个工作流中三个环节的数据边界：

1. **上游 AI 助手**：你主动发送给 ChatGPT / Gemini 等服务的餐食照片与文字描述，由你选用的 AI 服务商按其隐私政策处理。
2. **本快捷指令本身**：收到 JSON 后完全在 iPhone 本地完成校验、账本比对与 Apple 健康写入；**无任何网络请求动作，无任何健康数据读取动作**。
3. **存储与系统同步**：账本文件保存在「文件」App 中快捷指令所使用的存储路径（`Shortcuts/AI饮食记录/records/`）。若你的设备开启了 iCloud Drive 或 Apple 健康同步，账本与健康样本会随各自的系统/云服务提供方设置同步。

更多技术边界（例如缺乏跨文件+健康原子事务、并发窗口说明、未来重复导入提示文案的 UX 优化计划）请查阅 [KNOWN_LIMITATIONS_AND_CHECKLIST.md](KNOWN_LIMITATIONS_AND_CHECKLIST.md)。

---

## 9. 技术架构、开发指南、许可证与致谢

- **目录结构**：
  - [source/build_shortcut.py](source/build_shortcut.py) & [source/AI饮食记录.xml](source/AI饮食记录.xml)：洁净室 Python 生成器与未签名 Plist XML
  - [tests/](tests/)：45 项静态审计、WorkflowKit 原生反序列化、WAL/中断/并发与跨午夜离线回归测试
  - [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md)：JSON v1 通信协议（6 项必填 + 2 项可选）与 v2 指纹规范
  - [CHANGELOG.md](CHANGELOG.md)：版本变更记录
  - [AGENTS.md](AGENTS.md)：构建、校验、原生签名及从私人开发仓到独立公开仓的安全发布流程
  - [release-manifest.json](release-manifest.json)：官方构建产物 SHA-256 清单
- **开源许可证**：本项目代码、快捷指令工作流与文档采用 [MIT License](LICENSE)。
- **第三方致谢**：
  - 感谢 Federico Viticci / MacStories 的 [Shortcuts Playground](https://github.com/viticci/shortcuts-playground-plugin)（MIT License）提供快捷指令 Plist 结构约定及静态校验参考工具；
  - 感谢 PrajwalSood 的 [OpenNutriSync](https://github.com/PrajwalSood/OpenNutriSync)（GPL-2.0 License）提供 Shortcuts HealthKit 与 URL Scheme 导入模式参考（本发布包不含其源代码或工作流文件）。

---

## English Overview

**AI Diet Health Shortcut (`AI饮食记录`)** is a free, open-source, local-first iPhone Shortcut that converts AI-estimated meal JSON into **Apple Health** nutrition samples (`Dietary Calories`, `Protein`, `Carbohydrates`, and `Total Fat`).

- **Latest Verified Release**: [`v1.2.2`](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/tag/v1.2.2) — passed on-device iPhone verification for zero-write preview (`dry_run`), HealthKit logging, and duplicate-import skipping.
- **Direct Download**: [`AI饮食记录.shortcut`](https://github.com/pinelliazz/ai-diet-health-shortcut/releases/download/v1.2.2/AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95.shortcut) (SHA-256: `9d189e91c4e24437ea05a60c144e1963440657f223bba23f132f56bc35657569`, verifiable via [release-manifest.json](release-manifest.json)).
- **Key Features**: Works with any AI assistant (ChatGPT, Gemini, Claude) using [PROJECT_INSTRUCTIONS.md](PROJECT_INSTRUCTIONS.md) and [NUTRITION_PROTOCOL.md](NUTRITION_PROTOCOL.md); supports single-meal & batch import (up to 50 items), date-only local-time resolution, 5-save merged WAL ledgers with interrupt recovery, and safe deduplication.
- **Privacy & Honesty Notice**: Nutritional values are AI estimates (not exact measurements), and weight-loss results are never promised. Copying JSON and confirming in Shortcuts remain manual steps. The Shortcut itself makes **zero network requests** and **never reads Apple Health data**; meal photos/descriptions you send to an AI provider follow that provider's policies, and saved ledger files follow your iOS File Provider (e.g. iCloud Drive) sync settings.
- **License**: [MIT License](LICENSE).
