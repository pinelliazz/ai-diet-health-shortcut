# 更新日志

## v1.2.2 - 2026-12-02

- **首个公开发布正式版（已通过 iPhone 真机验收）**：在真实 iPhone 完成 `dry_run` 零写入预览、Apple 健康正式写入与重复导入跳过验证；离线自动化套件全部 45 项测试及 `plutil` 校验通过，原生签名包内部 1,245 项动作与 XML 完全一致。
- 提供可导入 iPhone 的签名快捷指令（`AI饮食记录.shortcut`）、通用 AI 助手指令（`PROJECT_INSTRUCTIONS.md`）和 JSON 数据协议（`NUTRITION_PROTOCOL.md`），输入继续保持 `version: 1`。
- 日常确认菜单提供「确认写入 Apple 健康」「查看明细」「取消」；预览流程提供「查看明细」「完成预览」「取消」；默认结果简洁不展示耗时，显式传入 `debug_timing` 时仍支持显示。
- 保留 4 项核心营养写入（`Dietary Calories`、`Protein`、`Carbohydrates`、`Total Fat`）、批量导入、仅日期本地时间拼装与逐餐 WAL 账本；自动跳过已完成且指纹一致的重复导入，并在同 ID 内容变更时阻止写入。
- 中断恢复以「待确认」标出需先到 Apple 健康核对的项目；进入恢复与执行前都会复查账本指纹、日期和状态，发现异常立即停止当前批次。兼容旧版账本指纹中的多行餐名与食物说明。
- 签名产物及源码 SHA-256 校验值见 [release-manifest.json](release-manifest.json)。
- **已知 UX 待优化项**：重复导入快速退出时的提示文案后续将进一步优化以更直观提示跳过状态（不影响本版去重逻辑与准确性）。
