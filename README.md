# GNOSIS Agent

GNOSIS 研究 AI Agent 如何把执行经验写入持久组件，以及自动评价如何影响后续学习。

GNOSIS studies how AI agents turn execution experience into persistent components and how automated evaluation shapes subsequent learning.

## 论文 / Paper

**When Evaluation Prevents Learning: Functional Accumulation in Self-Evolving Agents**

Zonghe Wu, Hanqi Liu, Shuyuan Luo, Yutian You · University College Dublin & Chang'an University

GitHub 修订版保留完整论文与可独立编译的 arXiv 源码包。

The revised preprint and its standalone arXiv source bundle are available on GitHub.

| 文件 / File | 用途 / Contents |
|---|---|
| [完整预印本 / Revised preprint](docs/arxiv/Zonghe_Wu_GNOSIS_Research_Preprint.pdf) | 正文 7 页、全稿 15 页 / 7-page main text, 15 pages total |
| [gnosis.tex](docs/arxiv/gnosis.tex) · [appendix.tex](docs/arxiv/appendix.tex) | LaTeX 源码 / LaTeX sources |
| [gnosis-arxiv.tar.gz](docs/arxiv/gnosis-arxiv.tar.gz) | arXiv 上传源码包 / Standalone arXiv source bundle |
| [压缩旧版 / Archived compressed PDF](<docs/arxiv/Zonghe_Wu_GNOSIS_Research_Preprint_under3MB_旧版.pdf>) | 上一版预印本 / Previous preprint |
| [references.bib](docs/arxiv/references.bib) | 可编辑参考文献；正文直接读取 `gnosis.bbl` / Editable bibliography; the manuscript reads `gnosis.bbl` directly |
| [records-v1](https://github.com/Jonah-Wu23/gnosis-agent/releases/tag/records-v1) | 已公开的历史和冻结跟进记录及重放统计 / Published historical and frozen follow-up records and replay statistics |

研究分为 2,006 次历史执行、462 次冻结跟进和 141 次新增干预。新增干预在 DeepSeek 与 Qwen 上开放编辑，并独立改变反馈。HR 的延期动作从 0/30 增至 30/30，其中 29/30 确认整题成功；原发布规则的保护任务条件仍拒绝全部 10 个纠正候选。Sales 编辑在两个模型家族中都采纳了评价器要求的公告前缀；业务判断取决于组织以 VP 的长期模板还是 Director 的本单指令为准。三份历史 Sales 候选跨 DeepSeek 检查点保留了公告格式，新检查点原断言通过 9/9，确认业务成功 8/9。

The study separates 2,006 historical executions, a 462-run frozen follow-up, and a 141-run intervention. With editing open on DeepSeek and Qwen, corrected feedback raised observed HR deferral actions from 0/30 to 30/30, with 29/30 confirmed business successes. The original protected-task release condition rejected all ten corrected candidates. Sales edits followed the evaluator's announcement prefix in both model families; business compliance depends on which instruction governs. Three unchanged Sales candidates kept the same announcement format across DeepSeek checkpoints, passing 9/9 original assertions on the newer checkpoint and achieving 8/9 confirmed business successes.

刘涵淇独立制定 30 题义务并盲审全部 141 次新增执行。作者侧另用 Codex 按同一义务体系复核 60 条历史执行，与两套既有参照各一致 42/60。冻结跟进中，按义务整理反馈未达到迁移目标；同题重试加入上一轮轨迹后，确认业务成功从 41/72 增至 49/72。

Hanqi Liu independently defined obligations for 30 tasks and adjudicated all 141 new executions blind. The authors separately used Codex to review 60 historical executions against those obligations, matching each earlier reference on 42/60. Organized feedback missed the transfer target in the frozen follow-up; giving a retry its prior trace raised confirmed business success from 41/72 to 49/72.

## 目录 / Repository layout

| 位置 / Path | 内容 / Contents |
|---|---|
| `docs/arxiv/` | 最终投稿文件 / Final submission files |
| `docs/ecai2027/` | 排版工作文件与可编辑图片 / Working manuscript files and editable figures |
| `engine/` | Agent 执行、持久修复与论文分析 / Agent execution, persistent repair, and paper analysis |
| `host/` | Cordis 组件宿主与 QuickJS 隔离运行库 / Cordis component host and QuickJS isolation runtime |
| `config/research_selection.json` | 固定任务划分与实验条件 / Fixed task splits and experimental conditions |
| `candidates/` | 基础组件 / Base components |

执行记录、重放验证与逐表统计打包在 [records-v1](https://github.com/Jonah-Wu23/gnosis-agent/releases/tag/records-v1)，解压后按 `MANIFEST.sha256` 逐文件校验。本机 `experiments/` 与 `state/` 保留工作副本，离线重算直接读取它们。仓库收录论文与分析代码，下载的参考论文和编译缓存留在本地。

The execution records, replay verification, and per-table statistics ship as the [records-v1](https://github.com/Jonah-Wu23/gnosis-agent/releases/tag/records-v1) release, verifiable file by file against `MANIFEST.sha256`. Working copies stay in local `experiments/` and `state/`, which offline recalculation reads directly. The repository carries the paper and the analysis code; downloaded reference papers and build caches stay local.

## 编译论文 / Build the paper

在 `docs/arxiv/` 中使用 pdfLaTeX 连续编译两次，输出为 `.build/gnosis.pdf`。上传包包含正文读取的参考文献与全部图片，可独立编译。

Run pdfLaTeX twice from `docs/arxiv/`. The output is `.build/gnosis.pdf`. The upload bundle includes the bibliography and every figure needed to compile independently.

```bash
mkdir -p .build
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=.build gnosis.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=.build gnosis.tex
```

## 重算论文分析 / Recalculate the analysis

在已有完整实验材料的 WSL 环境中，从仓库根目录执行：

From the repository root, in the WSL environment containing the complete experimental materials:

```bash
export PYTHONPATH=scratch/AutomationBench:.
GNOSIS_DISABLE_MODEL_CALLS=1 scratch/AutomationBench/.venv/bin/python -m engine.negative_result_offline --all
```

命令先检查保存的官方重放，再重算业务结果与统计表，输出到 `experiments/negative_result_offline/`，模型调用数为零。

The command checks the saved official replay, recalculates business outcomes and statistical tables, and writes to `experiments/negative_result_offline/` with zero model calls.

| 模块 / Module | 职责 / Purpose |
|---|---|
| `negative_result_offline.py` | 分析总入口 / Analysis entry point |
| `negative_result_replay.py` | 官方环境动作重放 / Action replay in the official environment |
| `negative_result_business.py` · `negative_result_evaluation.py` | 业务要求与评价错误分析 / Business obligations and evaluator defects |
| `negative_result_history.py` · `negative_result_requirements.py` | 编辑谱系与要求完成路径 / Edit lineage and obligation completion paths |
| `negative_result_components.py` | 组件调用与实际效果 / Component invocations and effects |
| `negative_result_transfer.py` · `negative_result_completion.py` | 迁移分析与统计整合 / Transfer analysis and statistical integration |
| `negative_result_figures.py` | 分析图表 / Analysis figures |

表中模块均位于 `engine/`。研究过程与证据入口见 [2026-10-16 证据记录](docs/GNOSIS-负结果论文证据稿-2026-10-16.md)。

All listed modules are in `engine/`. Research notes and evidence locations are recorded in the [2026-10-16 evidence notes](docs/GNOSIS-负结果论文证据稿-2026-10-16.md) in Chinese.

## Agent 实验 / Agent experiments

系统通过可执行组件保存经验，按组件首次影响执行的位置确定重测范围。实验使用 AutomationBench 的 API 工具集，每题最多 50 步，沿用基准原有的测试。模型使用 DeepSeek 官方 API 的 `deepseek-flash`，开启思考模式，`reasoning_effort=high`，温度为 1。

The system stores experience in executable components and determines retest scope from the first point at which a component affects execution. Experiments use AutomationBench's API toolset, a maximum of 50 steps per task, and the benchmark's original tests. The model is `deepseek-flash` through the official DeepSeek API, with thinking enabled, `reasoning_effort=high`, and temperature 1.

上游固定版本由 `engine/research_upstream.py` 校验。Python 补充依赖见 `engine/automation_requirements.txt`；AutomationBench 自身依赖由上游 `uv.lock` 固定。真实模型调用读取本地私有配置与凭据。

`engine/research_upstream.py` checks the pinned upstream revisions. Additional Python dependencies are listed in `engine/automation_requirements.txt`; AutomationBench's own dependencies are pinned by its upstream `uv.lock`. Live model calls read local private configuration and credentials.

| 上游 / Upstream | 提交 / Revision | 用途 / Purpose |
|---|---|---|
| [AutomationBench](https://github.com/zapier/AutomationBench) | `4a8e106` | 任务环境与评分器 / Task environments and evaluator |
| [StarHarness](https://github.com/ServiceNow/StarHarness) | `a56d8f6` | Adapter 契约与发布审查 / Adapter contract and promotion review |
| [ACE](https://github.com/ace-agent/ace) | `82709de` | 官方 Reflector 与 Curator / Official Reflector and Curator |

在配置完成的 WSL 环境中运行：

Run in the configured WSL environment:

```bash
export PYTHONPATH=scratch/AutomationBench:.
PY=scratch/AutomationBench/.venv/bin/python
```

| 命令 / Command | 用途 / Purpose | 模型调用 / Model calls |
|---|---|---|
| `$PY -m engine.run_research prepare` | 核对固定任务划分 / Check fixed task splits | 否 / No |
| `GNOSIS_DISABLE_MODEL_CALLS=1 $PY -m engine.run_research offline` | 检查执行机制 / Check execution mechanisms | 否 / No |
| `$PY -m engine.run_research baseline` | 基线执行 / Baseline execution | 是 / Yes |
| `$PY -m engine.run_research run` | 按断点运行原始实验 / Run the original experiment with checkpoint resume | 是 / Yes |
| `$PY -m engine.evo_path extract` | 提取历史演化谱系 / Extract historical evolution lineage | 否 / No |
| `$PY -m engine.evo_path_analysis analyze` | 分析历史演化谱系 / Analyze historical evolution lineage | 否 / No |

宿主检查在 `host/` 中执行 `npm run typecheck` 和 `npm run selftest`。研究设计见 [科研计划](docs/GNOSIS-科研计划.md)，产品范围见 [产品 PRD](docs/GNOSIS-产品PRD.md)。这些研究过程文档保留中文原文。

Run `npm run typecheck` and `npm run selftest` in `host/` to check the component host. The [research plan](docs/GNOSIS-科研计划.md) and [product PRD](docs/GNOSIS-产品PRD.md) describe the study design and product scope. These research process documents retain their Chinese originals.

## 作者与许可 / Author and license

Zonghe Wu（吴宗河）· University College Dublin & Chang'an University

[zonghe.wu@ucdconnect.ie](mailto:zonghe.wu@ucdconnect.ie) · [个人主页 / Website](https://jonah-wu23.github.io/)

本项目采用 [MIT License](LICENSE)。上游组件与论文模板保留各自许可。

This project uses the [MIT License](LICENSE). Upstream components and manuscript templates retain their respective licenses.
