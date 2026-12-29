# 参与贡献

## 最需要的

1. **误报**：真实、正常的数据或图片被报成问题。附上能复现的最小例子，隐去可识别信息。
2. **学科惯例**：在你的领域里很正常、外行却会当成疑点的做法。加到 [patterns.md](skills/paper-flaw-finder/references/patterns.md)，附出处。
3. **新检查**：要有公开发表的方法依据，说明误报来源，并带测试。

## 不接受

- 在 issue、PR 或示例里指控具体的人。讨论论文时请提供可复核的位置、材料和步骤，引用公开记录时附原始链接。
- 推断作者意图、对研究者或机构评分的功能。
- 帮人绕过检查的内容。

## 本地测试

```bash
python3 -m unittest tests.test_stats tests.test_data tests.test_refs tests.test_repo tests.test_report
uv run --no-project --with numpy --with opencv-python-headless --with pypdfium2 --with openpyxl --with xlrd python -m unittest tests.test_images tests.test_batch
```

改动检查逻辑时，两种测试都要有：该报的报出来，正常数据不报。

单篇和批量检查的合成材料仅用于本地回归测试，保存在 `tests/fixtures`。发布网页时只使用[公开案例](examples/cases/README.md)中的论文和数据，逐一核对论文、来源、撤稿记录与复现步骤。不要提交个人检查报告。

改动网站标题或首屏图表后，重跑 `assets/make_font.py` 和 `assets/make_banner.py`，同步检查中英文页面、仓库横幅和分享图。
