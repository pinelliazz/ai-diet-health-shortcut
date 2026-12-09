# AGENTS.md — Coding Agent 开发与版本管理规范

本文件约束所有协助维护「**AI饮食记录**」项目的 Coding Agent（包括 Codex、Antigravity、Claude Code 等）。

---

## 1. Git 版本管理（强制）

- **必须使用 Git 管理所有变更**：每次修改代码、快捷指令生成器、测试或文档前，先检查 `git status`；功能开发建议在特性分支进行，完成后合并回 `main`。
- **严禁通过复制整个项目目录作为版本备份**（例如禁止新建 `AI饮食记录_v2/`、`AI饮食记录_backup/` 等目录副本）。
- **版本发布流程**：
  1. 完整构建、校验并签名；
  2. 更新 `CHANGELOG.md`；
  3. 提交规范化 commit；
  4. 对正式版本创建附注标签。

---

## 2. 快捷指令构建、校验与签名流程（强制）

任何对快捷指令逻辑的修改都必须通过源码生成器完成，禁止手工直接修改二进制 `.shortcut` 或脱离 `build_shortcut.py` 编辑 `AI饮食记录.xml`：

1. 修改 `source/build_shortcut.py` 后运行重新生成 `source/AI饮食记录.xml`：
   ```bash
   python3 source/build_shortcut.py
   ```
2. 执行系统 plist 语法校验：
   ```bash
   plutil -lint source/AI饮食记录.xml
   ```
3. 使用 Shortcuts Playground 校验器（`--target-macos 27 --target-platform ios`）。参考表对 `Dietary Calories` 和 `Total Fat` 有已记录的标签差异。其余结构、接线、注释或参数错误需在签名前修复。
4. 使用 macOS 原生 `shortcuts` CLI（如 Shortcuts Playground 的 `sign_shortcut.sh`）将原始 XML 签名输出到根目录 `AI饮食记录 v<version>.shortcut`（例如 `AI饮食记录 v1.2.3.shortcut`；带时间戳的中间 XML 归档存放于被 `.gitignore` 忽略的 `archive/` 目录，不要提交进 Git）。

---

## 3. 测试、变更记录与验证诚实原则

- **测试要求**：每次提交前必须运行：
  ```bash
  SHORTCUTS_PLAYGROUND_VALIDATOR=path/to/validate_shortcut.py python3 tests/test_suite.py
  ```
  在装有 Python 3.10 或更高版本及 Shortcuts Playground 1.2.1 校验器的 Mac 上运行，将示例路径换成本机的验证脚本位置。确保全部单元测试与静态审计通过；新增协议字段、校验规则或状态机分支必须同步补充测试样例与用例。
- **严禁写入真实健康测试数据**：不得为了测试而在用户设备上执行会写入 Apple Health 的快捷指令；测试统一通过 `dry_run` 或离线模拟器完成。
- **严禁虚报验证结论**：不得将「`plutil` 校验通过」「Shortcuts Playground 校验通过」「macOS 签名成功」或「Python 模拟器测试通过」表述为「已在 iPhone 真机运行成功」。真机行为必须由用户在真实 iOS 设备验收。
- **必须更新 `CHANGELOG.md`**：任何对外行为、协议、权限、限制或构建产出变更，都必须在当次变更中同步更新 `CHANGELOG.md`（以及受影响的 `README.md`、`NUTRITION_PROTOCOL.md`、`PROJECT_INSTRUCTIONS.md`、`KNOWN_LIMITATIONS_AND_CHECKLIST.md`）。

---

## 4. 开源合规与隐私红线

提交代码或文档前，必须自查以下红线（`git diff` / `git log` 均不得出现）：
- **禁止出现本机绝对路径**。脚本使用 `Path(__file__)`、`Path.home()` 或环境变量定位文件。
- **禁止提交个人数据**。示例和测试使用合成数据。真实健康记录、个人账户信息、API 密钥及运行时账本 `records/*.json` 不得入库。
- **修改限于本仓库**。工具的全局配置由本机使用者管理。
- **保留开源归属与许可声明**：维护 `LICENSE` 与文档中对参考项目的归属说明，不引入许可证不兼容的代码。

---

## 5. 私人开发仓库向独立公开仓库的安全同步与发布流程（强制）

为避免个人历史提交、饮食账本、实验分支或本机信息泄露至开源社区，所有面向 GitHub 的正式发版必须严格遵循以下隔离同步规程：

1. **物理与历史彻底隔离**：
   - 私人开发仓库仅作日常开发与保留完整迭代历史之用，**严禁将私人仓库直接推送或挂载至公开 GitHub remote**。
   - 公开仓库只维护面向外部发布的干净提交历史与版本标签，不得同步私人实验分支、本地账本或归档备份目录。
2. **基于白名单的文件快照同步与公开资产保护**：
   - 发版前，在独立公开仓库检出中仅从已验收的私人稳定快照按**允许清单**同步核心发布文件（`source/`、`AI饮食记录 v<version>.shortcut`、`tests/`、`release-manifest.json`、`CHANGELOG.md`、`KNOWN_LIMITATIONS_AND_CHECKLIST.md`、`PROJECT_INSTRUCTIONS.md`、`NUTRITION_PROTOCOL.md`）；
   - **公开独有资产保护规则（强制）**：严禁直接用私人快照覆盖公开仓库独立维护的多语言文档、AI 引导文档与社区贡献内容，包括：`README.md`、`README.zh-CN.md`、`README.ja.md`、`README.de.md`、`README.fr.md`、`README.nb.md`、`NUTRITION_PROTOCOL.en.md`、`docs/instructions/`、`docs/INSTALL_WITH_AI.md`、`llms.txt`、`CONTRIBUTING.md` 以及已合并的社区 PR 改动；核心功能或协议变更时，必须在此基础上逐项人工核对并同步更新公开独有文档，而不是整文件覆盖。
   - 禁止覆盖或携带 `.gitignore` 之外的缓存、临时文件、本地目录备份或任何测试账本。
3. **发版前四项强制门禁**：
   - **构建与包一致校验**：确认 `source/build_shortcut.py` 重新生成的 XML 与库内 `source/AI饮食记录.xml` 语义完全一致；用 `aea` / `aa` 解包签名 `.shortcut`，确认包内 `Shortcut.wflow` 动作与参数与 XML 100% 一致，且记录进 `release-manifest.json` 的 SHA-256 无误。
   - **全量自动化与静态校验**：设置 `SHORTCUTS_PLAYGROUND_VALIDATOR` 运行全套测试（`python3 -m unittest discover -s tests -p "test_*.py" -v`），确认 100% 通过。
   - **隐私与身份复扫**：扫描全仓文本、示例 JSON、URL、Base64 与证书元数据，确认无真实饮食记录、本机绝对路径或个人邮箱；提交及附注标签仅使用项目标识或已核实的 GitHub 官方匿名邮箱，不修改本机全局 Git 配置。
   - **真机验收门禁**：仅在用户在真实 iPhone 完成对应版本的预览、写入与去重回归验收后，方可将 `release-manifest.json` 设为 `"status": "release"` 与 `"ios_device_validation": "passed"`。
4. **线上发布与产出回检**：
   - 更新 `README.md`、`CHANGELOG.md`、`KNOWN_LIMITATIONS_AND_CHECKLIST.md` 后创建定稿 commit 与附注标签 `vX.Y.Z`；
   - 推送 `main` 与 `vX.Y.Z` 至公开 GitHub 仓库并创建对应 Release，附上经核验的 `.shortcut` 安装包（不再重构建或重签）；
   - 从线上 Release 下载直链重新下载安装包，本地校验其 SHA-256 与 `release-manifest.json` 完全一致后方可视为发布完成。

---

## 6. 多语言文档维护规范

- **事实基准**：以简体中文文档（`README.zh-CN.md`、`PROJECT_INSTRUCTIONS.md`、`NUTRITION_PROTOCOL.md`）作为功能、协议、权限、隐私与已知限制的内容事实基准。
- **同步检查**：每当功能、JSON 协议、版本号、Release 下载直链、iCloud 分享链接、SHA-256 或安全说明发生变化时，必须同步检查并更新所有语言的 `README*.md`、`docs/instructions/PROJECT_INSTRUCTIONS.*.md`、`NUTRITION_PROTOCOL.en.md`、`docs/INSTALL_WITH_AI.md` 与 `llms.txt`。
- **一致性核对项**：
  1. 顶部多语言切换导航在所有语言中完整且相对路径正确，所有外部用户文档保持统一结构；
  2. 非中文 README 主标题（`H1`）使用各自自然本地化名称（不额外附带中文括号），正文操作步骤与按钮对照表保留必要的 `AI饮食记录` 名称及准确中文按钮翻译，绝不将「文档国际化」宣传为「快捷指令界面已完成国际化」；
  3. 版本号、Release 下载 URL、签名包 SHA-256 与 `release-manifest.json` 完全一致；未经独立解包校验的 iCloud 分享链接不得写入文档；
  4. 所有 JSON 字段名、校验上限、`id` 规则与合成示例保持一致；
  5. 隐私边界（上游 AI 服务 vs 纯本地快捷指令 vs 文件提供方同步）及真机验收边界表述一致，无夸大或个人隐私数据。
- **轻量原则**：直接维护仓库内清晰可读的 Markdown 文档，**不为多语言翻译引入复杂的静态站点或自动文档构建系统**。
