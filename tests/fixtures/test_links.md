# 合成测试样例 URL Scheme 链接（Safari / 自定义协议备用通道测试，含 `dry_run: true`）

> 所有测试 JSON 均为合成样例且包含 `"dry_run": true`；建议优先直接复制对应 JSON 文件内容运行快捷指令，也可在 Safari 中点击下方链接拉起测试。

## 01_single_meal.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22debug_timing%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261201-lunch-01%22%2C%22datetime%22%3A%222026-12-01%22%2C%22calories%22%3A650%2C%22protein%22%3A35%2C%22carbs%22%3A80%2C%22fat%22%3A20%7D%5D%7D`

## 02_batch_meals.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261201-breakfast-01%22%2C%22datetime%22%3A%222026-12-01%22%2C%22meal%22%3A%22%E6%97%A9%E9%A4%90%22%2C%22food%22%3A%22%E7%87%95%E9%BA%A6%E7%89%9B%E5%A5%B6%E7%B2%A5%E9%85%8D%E6%B0%B4%E7%85%AE%E8%9B%8B%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A420%2C%22protein%22%3A22%2C%22carbs%22%3A52%2C%22fat%22%3A12%7D%2C%7B%22id%22%3A%2220261201-drink-01%22%2C%22datetime%22%3A%222026-12-01%22%2C%22meal%22%3A%22%E9%A5%AE%E5%93%81%22%2C%22food%22%3A%22%E7%BE%8E%E5%BC%8F%E9%BB%91%E5%92%96%E5%95%A1%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A5%2C%22protein%22%3A0.3%2C%22carbs%22%3A0%2C%22fat%22%3A0%7D%2C%7B%22id%22%3A%2220261201-dinner-01%22%2C%22datetime%22%3A%222026-12-01T19%3A15%3A00%2B08%3A00%22%2C%22meal%22%3A%22%E6%99%9A%E9%A4%90%22%2C%22food%22%3A%22%E7%95%AA%E8%8C%84%E7%89%9B%E8%82%89%E6%84%8F%E9%9D%A2%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A690%2C%22protein%22%3A38%2C%22carbs%22%3A84%2C%22fat%22%3A21%7D%5D%7D`

## 03_duplicate_import.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261201-lunch-01%22%2C%22datetime%22%3A%222026-12-01%22%2C%22calories%22%3A650%2C%22protein%22%3A35%2C%22carbs%22%3A80%2C%22fat%22%3A20%7D%2C%7B%22id%22%3A%2220261201-snack-01%22%2C%22datetime%22%3A%222026-12-01%22%2C%22meal%22%3A%22%E5%8A%A0%E9%A4%90%22%2C%22food%22%3A%22%E6%97%A0%E7%B3%96%E9%85%B8%E5%A5%B6%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A110%2C%22protein%22%3A12%2C%22carbs%22%3A7%2C%22fat%22%3A3%7D%5D%7D`

## 04_conflict_same_id.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261201-lunch-01%22%2C%22datetime%22%3A%222026-12-01%22%2C%22meal%22%3A%22%E5%8D%88%E9%A4%90%22%2C%22food%22%3A%22%E9%A6%99%E7%85%8E%E9%B8%A1%E8%83%B8%E8%82%89%E7%B3%99%E7%B1%B3%E9%A5%AD%E5%8A%A0%E9%87%8F%E7%89%88%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A780%2C%22protein%22%3A42%2C%22carbs%22%3A88%2C%22fat%22%3A26%7D%5D%7D`

## 06_missing_fields.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261201-lunch-02%22%2C%22datetime%22%3A%222026-12-01%22%2C%22meal%22%3A%22%E5%8D%88%E9%A4%90%22%2C%22food%22%3A%22%E7%BC%BA%E5%B0%91%E8%9B%8B%E7%99%BD%E8%B4%A8%E5%AD%97%E6%AE%B5%E6%B5%8B%E8%AF%95%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A520%2C%22carbs%22%3A75%2C%22fat%22%3A12%7D%5D%7D`

## 07_abnormal_values.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261201-dinner-99%22%2C%22datetime%22%3A%222026-12-01T19%3A00%3A00%2B08%3A00%22%2C%22meal%22%3A%22%E6%99%9A%E9%A4%90%22%2C%22food%22%3A%22%E5%BC%82%E5%B8%B8%E8%B6%85%E5%A4%A7%E7%83%AD%E9%87%8F%E6%B5%8B%E8%AF%95%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A25000%2C%22protein%22%3A-10%2C%22carbs%22%3A100%2C%22fat%22%3A40%7D%5D%7D`

## 08_historical_backfill.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261128-dinner-01%22%2C%22datetime%22%3A%222026-11-28T19%3A15%3A00%2B08%3A00%22%2C%22meal%22%3A%22%E6%99%9A%E9%A4%90%22%2C%22food%22%3A%22%E4%B8%89%E6%96%87%E9%B1%BC%E6%B2%99%E6%8B%89%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A580%2C%22protein%22%3A36%2C%22carbs%22%3A42%2C%22fat%22%3A28%7D%2C%7B%22id%22%3A%2220261129-lunch-01%22%2C%22datetime%22%3A%222026-11-29%22%2C%22meal%22%3A%22%E5%8D%88%E9%A4%90%22%2C%22food%22%3A%22%E8%94%AC%E8%8F%9C%E9%B8%A1%E8%82%89%E5%8D%B7%EF%BC%88%E4%BB%85%E6%97%A5%E6%9C%9F%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A610%2C%22protein%22%3A32%2C%22carbs%22%3A74%2C%22fat%22%3A19%7D%5D%7D`

## 09_chinese_url_encoding.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261201-drink-02%22%2C%22datetime%22%3A%222026-12-01T15%3A05%3A00%2B08%3A00%22%2C%22meal%22%3A%22%E9%A5%AE%E5%93%81%22%2C%22food%22%3A%22%E7%87%95%E9%BA%A6%E6%8B%BF%E9%93%81%EF%BC%88%E6%97%A0%E7%B3%96%2F%E5%A4%A7%E6%9D%AF%EF%BC%89%2B%20%E5%85%A8%E9%BA%A6%E8%8B%8F%E6%89%93%E9%A5%BC%E5%B9%B2%20%26%20%E5%9D%9A%E6%9E%9C15g%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A245.5%2C%22protein%22%3A6.2%2C%22carbs%22%3A29.8%2C%22fat%22%3A11.4%7D%5D%7D`

## 10_user_cancel_dry_run.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261201-supper-01%22%2C%22datetime%22%3A%222026-12-01%22%2C%22meal%22%3A%22%E5%A4%9C%E5%AE%B5%22%2C%22food%22%3A%22%E6%B8%85%E8%92%B8%E9%B8%A1%E8%83%B8%E8%82%89%E7%89%87%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A220%2C%22protein%22%3A32%2C%22carbs%22%3A4%2C%22fat%22%3A8%7D%5D%7D`

## 11_partial_failure_recovery.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261201-lunch-recover%22%2C%22datetime%22%3A%222026-12-01T12%3A40%3A00%2B08%3A00%22%2C%22meal%22%3A%22%E5%8D%88%E9%A4%90%22%2C%22food%22%3A%22%E6%9D%82%E7%B2%AE%E9%A5%AD%E9%85%8D%E7%82%96%E7%89%9B%E8%82%89%EF%BC%88%E5%90%88%E6%88%90%E6%A0%B7%E4%BE%8B%EF%BC%89%22%2C%22calories%22%3A720%2C%22protein%22%3A34%2C%22carbs%22%3A82%2C%22fat%22%3A26%7D%5D%7D`

## 14_zero_macro_valid.json

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A1%2C%22dry_run%22%3Atrue%2C%22records%22%3A%5B%7B%22id%22%3A%2220261201-drink-03%22%2C%22datetime%22%3A%222026-12-01%22%2C%22calories%22%3A120%2C%22protein%22%3A28%2C%22carbs%22%3A0%2C%22fat%22%3A0%7D%5D%7D`

## 05_invalid_json.txt

- 链接：`shortcuts://run-shortcut?name=AI%E9%A5%AE%E9%A3%9F%E8%AE%B0%E5%BD%95&input=text&text=%7B%22version%22%3A%201%2C%20%22records%22%3A%20%5B%7B%22id%22%3A%20%22broken%22`
