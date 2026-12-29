<p align="center"><img src="assets/banner.svg" alt="论文查漏 · 一个 Skill，找出论文里的漏洞" width="100%"></p>

<p align="center"><b>简体中文</b> · <a href="README.en.md">English</a> · <a href="https://get-ai-team.github.io/paper-flaw-finder/">项目网站</a> · <a href="https://get-ai-team.github.io/paper-flaw-finder/demo/">真实案例报告</a></p>

**论文查漏（Paper Flaw Finder）** 是 [Get Run](https://get-apikey.com/) 发起的开源 Skill。它核对统计结果、图片、原始数据和参考文献，指出问题在原文哪里、影响哪项结论，以及接下来如何复核。支持单篇稿件和多篇公开论文。

- **投稿前自查**　“核对摘要、正文和表格中的样本量和均值，列出投稿前需要更正的地方。”
- **辅助审稿**　“论文的主要结论由哪些图表支撑？哪些判断还需要补充证据？”
- **文献调研**　“比对这个课题组近五年的公开论文，找出共用的图像和数据，列出原文位置。”

## 安装

将下面的指令发给你的 AI 助手。

```text
帮我安装「论文查漏」Skill。将 https://github.com/Get-AI-Team/paper-flaw-finder 里的 skills/paper-flaw-finder 文件夹原样下载到你的技能目录。如果已有同名技能，请先问我再覆盖。安装完成后，告诉我如何检查一篇论文、核对一处数据或批量比对公开论文。
```

也可以用终端安装。

```bash
npx skills add Get-AI-Team/paper-flaw-finder
```

**Claude Code** 支持插件安装。

```text
/plugin marketplace add Get-AI-Team/paper-flaw-finder
/plugin install paper-flaw-finder@get-run
```

**Get Run 桌面端** 可以克隆仓库，在“设置 → 导入 → 技能”中选择 `skills` 文件夹，启用 `paper-flaw-finder`。其他支持 Skill 的助手也可以直接使用。

需要 Python 3.10 或以上版本。检查图片、读取 Excel 或批量处理时还需要 [uv](https://docs.astral.sh/uv/)。复核图像需要能看图的模型。

## 真实案例

这两篇论文均有学校通报和期刊撤稿声明。以下展示对公开数据的复核，结果公布在先。

- [同济大学 · Nature](https://get-ai-team.github.io/paper-flaw-finder/#nature)　图 4c 与扩展数据图 6m 的 35 对数值，按表格顺序逐行相减，差值全部为 5。[原文](https://www.nature.com/articles/s41586-024-08248-5) · [撤稿声明](https://www.nature.com/articles/s41586-026-10942-5)
- [南开大学 · Nature Cancer](https://get-ai-team.github.io/paper-flaw-finder/#cancer)　图 5m 最后两组的 8 对数值中，7 对的整数部分不同，小数部分相同。[原文](https://www.nature.com/articles/s43018-023-00715-8) · [撤稿声明](https://www.nature.com/articles/s43018-026-01224-0)

[查看数据来源和复现步骤](examples/cases/china.md) · [查看另外两篇美国案例](examples/cases/us.md)

## 检查内容

| 检查项目 | 检查方式 |
| --- | --- |
| [统计结果](skills/paper-flaw-finder/references/check-stats.md) | 复算 p 值，核对样本量、均值、标准差、百分比与置信区间 |
| [图片](skills/paper-flaw-finder/references/check-images.md) | 定位重合、翻转、裁切等情况，回查图注和样本说明 |
| [原始数据](skills/paper-flaw-finder/references/check-data.md) | 检查重复行、固定差值、相同小数和异常分布，核对计算及采样方式 |
| [参考文献](skills/paper-flaw-finder/references/check-refs.md) | 核验题名、DOI、撤稿或更正记录，阅读关键引文的原始出处 |
| [论据与结论](skills/paper-flaw-finder/references/reading-checklist.md) | 核对对照组、分析单位及结论的适用范围，检查证据是否充分 |

## 批量检查与跨论文比对

按作者、ORCID 或机构确定文献范围。遇到同名记录先确认身份，再从 arXiv、PMC、Europe PMC、OpenAlex 等来源获取开放材料。默认最多 60 篇，可限制年份和篇数。逐篇初筛后，交叉比对图片和数据，再回原文复核。首次运行会下载约 70 MB 的 [Retraction Watch 数据](https://gitlab.com/crossref/retraction-watch-data)。

单篇报告默认保存为 `paper-review.md`，批量报告为可离线查看的单个 HTML 文件。详见[批量流程](skills/paper-flaw-finder/references/batch.md)。

<p align="center"><a href="https://get-ai-team.github.io/paper-flaw-finder/demo/"><img src="site/img/report.zh.webp" alt="四篇真实论文的复核报告，含数据位置、计算过程和撤稿记录" width="860"></a></p>

[打开真实案例报告](https://get-ai-team.github.io/paper-flaw-finder/demo/)，逐篇查看上述四篇已撤稿论文的公开数据及复核过程。

## 如何理解报告

| 复核结果 | 含义 |
| --- | --- |
| 🔴 重大矛盾 | 已核实的冲突改变主要结论，或使其失去依据 |
| 🟠 重要异常 | 影响关键图表或比较，影响范围仍需确认 |
| 🟡 有待核实 | 证据不足，需要补充记录或说明 |
| 🔵 一般差错 | 有独立依据可以更正，不改变结论 |
| 🟢 已合理解释 | 方法、图注或原始记录已有合理说明 |

自动匹配统一标为“待复核”。按[复核规则](skills/paper-flaw-finder/references/verdict.md)和[常见情形](skills/paper-flaw-finder/references/patterns.md)逐条核对，重要问题必须说明对结论的影响。旧版 `review.json` 的前两级需要重新复核并补充 `impact` 字段。已安装旧版的用户请按新名称重新安装，确认后停用旧版，避免重复触发。

## 覆盖范围和隐私

- 结果受材料质量和方法适用性限制。没有全文时只查公开记录，不绕过付费墙。工具不查文字重复率、代写和署名争议，也不给作者或机构打分。
- 报告保存在本地。AI 模型会读到你提供的材料，审稿前请确认单位与期刊允许。未公开稿件的联网文献检查先征得同意。
- 文献核验会向 Crossref 和 doi.org 发送题名、作者及 DOI。批量检索会向论文数据库、身份服务和出版社网站发送姓名、机构名与文献编号。

## 参与改进

欢迎提交可复现的误报、学科惯例和新的检查方法。请阅读[贡献指南](CONTRIBUTING.md)。项目按 [MIT 许可](LICENSE) 发布。

检查方法参考 GRIM、statcheck、Bik 等人的图片分类和 INSPECT-SR，详见[统计方法](skills/paper-flaw-finder/references/stats-methods.md)。[Get Run](https://get-apikey.com/) 提供桌面 AI 智能体与模型 API，本项目也能独立运行。
