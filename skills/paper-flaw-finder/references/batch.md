# 批量检查公开论文

按作者、ORCID 或机构圈定公开文献，逐篇检查并交叉比对，最后出一份 HTML 报告：先是概览，再是每一篇，左侧导航可以跳转。

脚本负责找论文、下载和初筛，**你负责复核**。没有复核过的线索不是结论。

## 1. 先确认是谁

同名的人很多，拼音名尤其多。认错人，后面全错。

```bash
uv run scripts/batch.py who "Given Family" --org "University Name"   # 按作者检索
uv run scripts/batch.py who --org "机构名"                            # 查机构
```

- 中文名先换成英文署名：拼音，两种顺序都试（`Xiaoming Wang`、`Wang Xiaoming`）。机构用英文全名，`who --org` 认中文，会给出英文名和 ROR 编号。
- 候选只有一个，或单位、领域都对得上，直接往下做。
- **有两个以上对得上的，列出姓名、单位、领域、篇数，请用户选。** 用户没给单位，又分不清时，也要问。
- 优先用 ORCID，其次 OpenAlex 编号，最后才是“姓名加单位”。换过单位的，几个单位用分号隔开写在 `--org` 里。

## 2. 找论文、下载

```bash
uv run scripts/batch.py fetch 目录 --orcid 0000-0000-0000-0000 --name "Given Family" --org "单位一; 单位二"
uv run scripts/batch.py fetch 目录 --org "University Name" --ror https://ror.org/xxxxxxxxx --max 100
```

来源：arXiv、PMC 开放全文、Europe PMC、ORCID、OpenAlex、出版社的开放 PDF，撤稿记录用 Retraction Watch。默认最多 60 篇，用 `--max`、`--from`、`--to` 调整。60 篇大约要几分钟，先告诉用户在做什么。

看输出里的 `sources`：有没查成的来源，报告里会写明。OpenAlex 提示额度用完时，可以等第二天，或请用户设 `OPENALEX_API_KEY`（免费）。

不绕付费墙，不用盗版站。用户自己有权限的 PDF，可以放进 `目录/papers/编号/paper.pdf` 再检查。

## 3. 检查

```bash
uv run scripts/batch.py check 目录
```

单篇查：图片重复，数据表里的随机数特征、固定差值、整段重复，p 值和百分比，撤稿文献，对不上的 arXiv 引用，异常术语，arXiv 标注的文字重叠。**跨论文查**：不同论文之间重复使用的照片和数字，这是只看一篇时发现不了的。

结果在 `目录/scan.json`：`cross` 是跨论文的线索，`papers[].leads` 是每一篇的。

## 4. 复核

优先核对影响主要结论的检验、图表和原始数据，再检查局部差错与引用。跨论文匹配要同时打开涉及的论文，核对版本和数据来源。程序标记的匹配强度只用于安排核对顺序，不能直接定级。

每一条都要：打开原文，在 `目录/papers/编号/` 里；图片线索先看 `目录/evidence/` 里的对照图，再对图注；按 [verdict.md](verdict.md) 定级。线索多时，如果能开子 agent，按论文分给它们并行看，给它们 verdict.md 和对应的论文目录，由你汇总。

脚本常见的误报，判 `drop`：
- 局部放大图，同一视野的单通道与合成图，图注写明的共用对照。
- 电泳条带本来就相似，对齐后细节并不一致。
- 两篇是同一篇的不同版本，或者写明了用的是同一批样本、同一个队列。
- 两篇表格里引用了同一份参考值或基线结果。
- PDF 取字串行造成的 p 值和参考文献错误。

在官方记录中单列撤稿和更正，标明出处和日期。没有线索的论文写明只做过自动检查。用户点名要细看的，按单篇流程通读。

## 5. 写 review.json，出报告

在 `目录/review.json` 里按 `scripts/make_report.py` 文件头的格式写入复核结果。正文使用用户的语言。英文报告应同时提供英文的 `where` 和 `detail`。

- 等级代号为 `critical` 重大矛盾、`important` 重要异常、`unclear` 有待核实、`error` 一般差错、`cleared` 已合理解释、`drop` 抽取误报。
- 前两级必须写全 title、why、tried、open、impact 和 need。每项都要能回到原文位置。旧版按成因记录的等级需按影响重新复核，不要直接替换代号。
- 用 `headline` 说明检查范围和优先复核项，例如“24 篇论文中，有一处统计结果需要重新核算”。在 `next` 给出具体步骤。
- 未复核的项目留空不填，报告会将它们列为待复核。

```bash
python3 scripts/make_report.py 目录 --lang zh     # 或 en
```

检查输出的 `warnings` 和 `not_reviewed_total`。处理措辞提醒，把本地报告路径及要点告诉用户，注明尚未核对的范围。

## 使用边界

- 只评价证据，不对作者、机构打分或排名。抽样会优先纳入有撤稿等记录的论文，不可据此推算整个机构。
- 仅使用与论文相关的公开学术记录。报告保存在本地，不替用户对外发布。
