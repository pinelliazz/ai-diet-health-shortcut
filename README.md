# AI饮食记录

用 iPhone 快捷指令把饮食 JSON 转成 Apple 健康里的营养样本，记录膳食能量、蛋白质、碳水化合物和脂肪。你可以用任何能生成标准 JSON 的 AI 助手估算餐食。

> v1.2.2 是首个拟公开版本，iPhone 真机回归待完成。

## 在 iPhone 上试用

1. 在 iPhone 下载 [AI饮食记录.shortcut](AI饮食记录.shortcut)。如果链接打开 GitHub 文件预览，选择下载原始文件。在「文件」中打开下载的文件，点「添加快捷指令」。也可以先下载到 Mac，再通过 AirDrop 发送到 iPhone。
2. 复制下面的合成 JSON，打开「快捷指令」App，运行「AI饮食记录」。如果 iPhone 询问是否允许粘贴，选择允许。
3. 查看日期和营养值，点「完成预览」。结果「预览完成」会提示 Apple 健康和账本均未写入。示例中的 `"dry_run": true` 只执行校验和预览，请保留该标志。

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

## 日常记录

1. 将 [AI 助手指令](PROJECT_INSTRUCTIONS.md) 复制给你要使用的 AI。若应用支持项目资料或文件上传，可在同一个项目或对话中提供 [JSON 协议](NUTRITION_PROTOCOL.md)。
2. 告诉 AI 你实际吃了什么、份量和当地进餐日期。复制 AI 输出的 JSON，再运行「AI饮食记录」。日常记录省略 `dry_run` 和 `debug_timing`。
3. 核对归属日期和营养值，需要时点「查看明细」，然后点「确认写入 Apple 健康」。首次正式写入时，iPhone 可能询问是否允许写入各项营养数据和保存账本。只提供日期时，快捷指令使用运行时的本地时分秒作为统计时间。

Apple 健康会累加同类营养样本。同一餐重复估算时保留原 `id`。快捷指令会跳过账本中已完成且内容一致的记录，拦截同一 `id` 下日期或营养值有变更的记录。通过「健康」App 或其他应用写入的样本不在这份账本里，已经录入的餐食请跳过。

如果上次写入中断，用同一份 JSON 重试。按恢复提示去 Apple 健康核对「待确认」的项目；拿不准是否已写入，就选「稍后处理」。等一次导入结束后再开始下一次。

## 隐私和权限

- **AI 助手**。你主动发送给 AI 服务的餐食文字或照片由该服务处理。
- **快捷指令**。收到 JSON 后在 iPhone 上校验，向 Apple 健康写入营养样本，并将记录 ID、时间、展示标签、指纹和写入状态保存到账本。快捷指令无网络请求和 Apple 健康读取动作。
- **存储**。账本保存在「文件」App 中快捷指令使用的存储位置。如果由 iCloud Drive 等文件提供方管理，账本可能随其设置同步。Apple 健康数据也遵循各自的设备同步设置。

## 开发与核验

- 生成器和未签名 XML 位于 [source/](source/)，离线测试位于 [tests/](tests/)。
- [发布清单](release-manifest.json) 记录生成器、XML 和原生签名快捷指令的 SHA-256。可运行 `shasum -a 256 'AI饮食记录.shortcut'` 核对下载文件。
- [已知限制与测试清单](KNOWN_LIMITATIONS_AND_CHECKLIST.md) 说明中断恢复、并发保护和 iPhone 验收步骤。[开发指南](AGENTS.md) 记录构建、校验和签名流程。

## 许可与致谢

项目遵循 [MIT 许可证](LICENSE)。感谢 Federico Viticci / MacStories 的 Shortcuts Playground 提供快捷指令 Plist 规范和校验工具，以及 PrajwalSood 的 OpenNutriSync 提供 `WFQuantityFieldValue` 结构参考。
