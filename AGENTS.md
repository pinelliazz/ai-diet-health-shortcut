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
4. 使用 macOS 原生 `shortcuts` CLI（如 Shortcuts Playground 的 `sign_shortcut.sh`）将原始 XML 签名输出到根目录 `AI饮食记录.shortcut`（带时间戳的中间 XML 归档存放于被 `.gitignore` 忽略的 `archive/` 目录，不要提交进 Git）。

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
