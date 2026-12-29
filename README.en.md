<p align="center"><img src="assets/banner.en.svg" alt="Paper Flaw Finder · Find the flaws in your paper" width="100%"></p>

<p align="center"><a href="README.md">简体中文</a> · <b>English</b> · <a href="https://get-ai-team.github.io/paper-flaw-finder/en/">Website</a> · <a href="https://get-ai-team.github.io/paper-flaw-finder/en/demo/">Sample report</a></p>

**Paper Flaw Finder** is an open-source skill from [Get Run](https://get-apikey.com/). Check statistics, figures, data and references in one manuscript or compare open papers. Each finding points to the source, explains how it affects the conclusions and suggests what to verify.

- **Before submission** — “Check the sample sizes and means in my abstract against the text and tables. What should I fix?”
- **During peer review** — “Which results support the main claims? Where would you ask for more evidence?”
- **Literature reviews** — “Compare this group’s open papers from the last five years for shared figures and data.”

## Installation

Send the following prompt to your AI agent. The skill instructions are in Chinese. You can request a report in English.

```text
Install Paper Flaw Finder. Download the skills/paper-flaw-finder folder from https://github.com/Get-AI-Team/paper-flaw-finder unchanged into your skills directory. Ask before overwriting an existing skill. Then explain in English how to check a paper, verify a result or compare open papers. Respond in English.
```

Or run this command in your terminal.

```bash
npx skills add Get-AI-Team/paper-flaw-finder
```

**Claude Code** also supports plugin installation.

```text
/plugin marketplace add Get-AI-Team/paper-flaw-finder
/plugin install paper-flaw-finder@get-run
```

**Get Run desktop** users can clone the repository, select the `skills` folder under Settings → Import → Skills and enable `paper-flaw-finder`. The skill also works with other compatible agents.

Use Python 3.10 or later. Install [uv](https://docs.astral.sh/uv/) for images, Excel files and batch checks. Reviewing figures requires a model that can see images.

## How a finding works

The [fictional sample manuscript](examples/demo/paper.md) reports t(30) = 1.85 and p = .041 for a water maze experiment. The methods specify a two-sided test at .05.

> **Critical conflict · The test does not support the stated result**
>
> Recomputing the two-sided p value gives about .074. This test is the only statistical evidence for the spatial memory claim. Check group assignments, individual latencies and the original statistical output before revising the result.

The same paper uses an identical image in Figures 2A and 3A. The caption explicitly documents a shared control, so the report marks this match as explained. See the [single-paper report](examples/demo/report.md) and [answer key](examples/demo/answers.md) in Chinese.

| Check | What the skill examines |
| --- | --- |
| [Statistics](skills/paper-flaw-finder/references/check-stats.md) | Recomputed p values, sample sizes, means, standard deviations, percentages and confidence intervals |
| [Figures](skills/paper-flaw-finder/references/check-images.md) | Overlap, flips and crops, with captions and sample labels for context |
| [Source data](skills/paper-flaw-finder/references/check-data.md) | Duplicate rows, fixed offsets, identical decimals and distributions in light of the study design |
| [References](skills/paper-flaw-finder/references/check-refs.md) | Titles, DOIs, notices and whether key sources support the cited claims |
| [Claims and evidence](skills/paper-flaw-finder/references/reading-checklist.md) | Controls, units of analysis and limits on generalization |

## Compare open papers

Select papers by researcher, ORCID or institution. The skill checks ambiguous identities before retrieving open materials from arXiv, PMC, Europe PMC, OpenAlex and other sources. The default limit is 60 papers. You can set a date range and a different limit. The first run downloads about 70 MB of [Retraction Watch data](https://gitlab.com/crossref/retraction-watch-data).

The agent reviews matches against the source papers and compares figures and numbers across studies. Single-paper reports default to `paper-review.md`. Batch reports are self-contained HTML files. See the [batch instructions](skills/paper-flaw-finder/references/batch.md).

<p align="center"><a href="https://get-ai-team.github.io/paper-flaw-finder/en/demo/"><img src="site/img/report.en.webp" alt="Findings for 24 fictional papers, with navigation by paper and year" width="860"></a></p>

[Open the sample report](https://get-ai-team.github.io/paper-flaw-finder/en/demo/). The people, institution, papers, images and data are all fictional.

## Review criteria

| Level | Meaning |
| --- | --- |
| 🔴 Critical conflict | Verified evidence changes or undermines a central conclusion |
| 🟠 Major discrepancy | A key figure or comparison is affected and the full impact is still unclear |
| 🟡 Needs verification | More records or clarification are needed |
| 🔵 Minor error | An independently supported correction leaves the conclusion unchanged |
| 🟢 Explained | The methods, captions or records explain the observation |

Automatic matches start as “To review”. Apply the [review criteria](skills/paper-flaw-finder/references/verdict.md) and [examples](skills/paper-flaw-finder/references/patterns.md) to each match. Reassess the two highest levels in older `review.json` files and add an `impact` field. If upgrading, install the renamed skill and disable the previous version once the new one works.

## Coverage and privacy

- Results depend on the available material and the checks that apply. For papers without an open full text, only public notices are checked. The skill does not bypass paywalls, check for plagiarism, ghostwriting or authorship disputes, or rate researchers or institutions.
- Reports stay on your device. Your AI model reads the material you provide. Check institutional and journal policies before using unpublished work. The skill asks before looking up references from unpublished manuscripts.
- Reference checks send titles, authors and DOIs to Crossref and doi.org. Batch retrieval sends researcher names, affiliations and paper identifiers to bibliographic services, identity registries and publishers.

## Contributing

We welcome reproducible false positives, field-specific conventions and new checks. See the [contribution guide](CONTRIBUTING.md) and [MIT license](LICENSE).

Methods draw on GRIM, statcheck, Bik and colleagues’ image classification and INSPECT-SR. See [statistical methods](skills/paper-flaw-finder/references/stats-methods.md). [Get Run](https://get-apikey.com/) provides desktop AI agents and model APIs. The skill also runs independently.
