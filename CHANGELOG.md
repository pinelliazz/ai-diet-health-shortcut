# 更新日志

## v1.2.3

- **快捷指令显示名称与包名统一携带版本号**：由 [build_shortcut.py](source/build_shortcut.py) 中的 `SHORTCUT_BASE_NAME` / `SHORTCUT_VERSION` / `SHORTCUT_DISPLAY_NAME` / `SIGNED_SHORTCUT_FILENAME` 统一管理，导入 iOS 快捷指令 App 后直接显示为「**AI饮食记录 v1.2.3**」（GitHub Release 英文直链安装包 `AI-Diet-Health-Shortcut-v1.2.3.shortcut` 默认导入为「**AI-Diet-Health-Shortcut-v1.2.3**」，无需手动改名；仓库源码根目录及标签直链 `AI饮食记录 v1.2.3.shortcut` 导入为「**AI饮食记录 v1.2.3**」，两者二进制完全一致）。后续版本随生成器版本号自动同步更新；同时保持账本目录 `AI饮食记录/records/` 与去重逻辑完全不变，新旧版本可并存且无缝共享既有账本。
- **修复历史饮食补录写入当天的问题**：将 `is.workflow.actions.health.quantity.log` 的 `WFQuantitySampleDate` 参数从 `WFTextTokenAttachment` 修正为 iOS `WFDateFieldParameter`（`WFDateFieldParameterState`）要求的 `WFTextTokenString` 占位符格式，避免 iOS 快捷指令丢失变量绑定而回退为当前日期。
- **加强写入前日期完整性校验**：为带时区的完整 ISO 8601 时间戳增加本地中午锚点（`12:00:00`）+ UTC 纪元秒一致性核验；对复用同日已存账本时间增加目标 `yyyy-MM-dd` 回比；Stage 5 直接索引阶段三已校验的原生 `Date` 对象列表（`Normalized Dates`）并在写入 `pending` 账本与 Apple 健康前强制复核空值、纪元秒、v2 指纹前缀及目标日历日，任一异常即安全中止且禁止回退为当天。
- **验证状态边界**：保留 `version: 1`、WAL 5 次保存、去重账本兼容、并发复查与数值强转机制。51 项离线测试全部通过；iPhone 真机已验收版本号显示、原 ID 仅日期历史补录、Apple 健康四项样本归属目标历史日期及热量累计增量，以及历史重复导入拦截（其余完整 ISO 时间戳与跨日期批量真机实测尚待开展，详见 [已知限制与真机验收记录](KNOWN_LIMITATIONS_AND_CHECKLIST.md) 与 [发布清单](release-manifest.json)）。

## v1.2.2（首个拟公开版本）

- 提供可导入 iPhone 的签名快捷指令、`dry_run` 预览示例、通用 AI 助手指令和 JSON 协议。输入继续使用 `version: 1`。
- 日常菜单提供「确认写入 Apple 健康」「查看明细」「取消」。预览流程提供「查看明细」「完成预览」「取消」。默认结果省略计时，显式启用 `debug_timing` 时仍显示。
- 保留四项营养写入、批量导入、仅日期处理和逐餐账本。账本识别重复导入，同一 ID 下数据变更时阻止写入。
- 中断恢复以「待确认」标出需到 Apple 健康核对的项目。快捷指令复查账本的指纹、日期和各项状态，发现账本失效或记录变化即停止批次。兼容旧式账本指纹中的多行餐名和食物说明。
- 签名产物和源码校验信息见 [发布清单](release-manifest.json)。iPhone 真机回归待完成。
