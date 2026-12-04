# GNOSIS Agent

GNOSIS 研究 AI Agent 如何把执行经验写入持久组件，以及自动评价如何影响后续学习。

GNOSIS studies how AI agents turn execution experience into persistent components and how automated evaluation shapes subsequent learning.

## 论文 / Paper

**When Evaluation Prevents Learning: Functional Accumulation in Self-Evolving Agents**

Zonghe Wu, Hanqi Liu, Shuyuan Luo, Yutian You · University College Dublin & Chang'an University

| 文件 / File | 内容 / Contents |
|---|---|
| [修订预印本 / Revised preprint](<docs/arxiv/Zonghe_Wu_GNOSIS_Research_Preprint.pdf>) | 共 17 页：正文 1–7，参考文献 8，附录 9–17 / 17 pages: main text 1–7, references 8, appendices 9–17 |
| [独立源码包 / Standalone source bundle](<docs/arxiv/gnosis-arxiv.tar.gz>) | 含排版模板、文献与全部配图 / Includes the class, bibliography, and figures |
| [验收报告 / Acceptance report](<docs/arxiv/manuscript_acceptance_report.pdf>) | 版式、独立重编译、重放与图 1 校验 / Layout, clean build, replay, and Figure 1 checks |
| [主文 / Main text](<docs/arxiv/gnosis.tex>) · [附录 / Appendix](<docs/arxiv/appendix.tex>) · [参考文献 / Bibliography](<docs/arxiv/references.bib>) | 可编辑源码；排版读取[已生成的文献表](<docs/arxiv/gnosis.bbl>) / Editable sources and the [typeset bibliography](<docs/arxiv/gnosis.bbl>) |
| [records-v1](<https://github.com/Jonah-Wu23/gnosis-agent/releases/tag/records-v1>) | 历史执行、冻结跟进记录与逐表统计 / Historical and frozen follow-up records with per-table statistics |
| [replay-v1](<https://github.com/Jonah-Wu23/gnosis-agent/releases/tag/replay-v1>) | 60 条冻结执行、断言定义与单断言重放脚本 / 60 frozen runs, assertion definitions, and the single-assertion replay script |

**中文。** 研究追踪了 2,006 次历史执行和 462 次冻结跟进。刘涵淇为 30 道题独立制定业务判据，随后在隐去模型和反馈条件的情况下评阅 141 次 HR 与 Sales 干预执行。HR 按原反馈编辑后，30 次重试均未登记延期；修正反馈后 30 次均已登记，29 次完成整项业务，原发布规则仍拦下全部 10 个修正候选。两个模型家族的 Sales 编辑都采纳了评分器要求的公告前缀；公告是否合规取决于 VP 的长期指令与 Director 的本单指令谁优先。三份未改动的 Sales 候选在较新的 DeepSeek 检查点通过原断言 9/9，业务成功 8/9。作者另用 Codex 复核了 462 次跟进中的 60 条记录，与两套既有参照各一致 42/60。

修订稿将缺失证据分为四类，并单独检验八种权威优先组合。在自由文本条件下，按业务义务整理反馈与使用原始反馈相比，迁移业务成功少 1 次（40/72 对 41/72）。给未决结果取所有可能值，差值仍在 −6.94 至 +4.17 个百分点之间，低于预设的 +10 个百分点。同题重试加入上一次的轨迹，成功数从 41/72 增至 49/72。客服 Gorgias 案例先用 3 次执行确认在位版本符合保护条件，再用确定性脚本核验 66 次正式执行。修正反馈后，30 次重试中有 27 次登记了停产商品的缺陷，26 次完成整项业务；原保护规则拦下 10 个修正候选中的 9 个。另一次在线比较共执行 114 次：GRASP 门禁放行 1/3，固定门禁放行 0/3。获准版本在财务任务上的业务成功从 2/2 降至 0/2；六道独立题上，固定版本成功 7/12，GRASP 版本成功 6/12。

**English.** The study traces 2,006 historical executions and 462 frozen follow-up runs. Hanqi Liu independently defined obligations for 30 tasks and reviewed 141 HR and Sales intervention runs blind to model and feedback condition. In HR, original feedback produced no deferrals in 30 retests; corrected feedback produced all 30, with 29 full business successes. The original release rule blocked all ten corrected candidates. Both model families adopted the evaluator's Sales announcement prefix; compliance depends on whether the VP's standing rule or the Director's instruction for that deal governs. Three unchanged Sales candidates passed the original assertions in 9/9 retests on the newer DeepSeek checkpoint and achieved 8/9 business successes. A separate author-side Codex audit reread 60 of the 462 runs and matched each of two earlier references on 42/60.

The revision separates four mechanisms of missing evidence from eight choices of governing authority. With free text, organized feedback yielded 40/72 confirmed successes on transfer tasks versus 41/72 with raw feedback. Across all assignments of unresolved outcomes, the difference ranged from −6.94 to +4.17 percentage points, below the +10-point target. On the same task, giving the retry its prior trace raised successes from 41/72 to 49/72. In Gorgias customer support, three runs qualified an incumbent for protection; deterministic checks scored the 66 formal executions. Corrected feedback logged a discontinued product's defect in 27/30 retests and achieved 26/30 full successes. The original rule blocked nine of ten corrected slots. In a separate 114-execution comparison, the GRASP gate released 1/3 proposals and the fixed gate 0/3. The released version lost both Finance business successes (2/2 to 0/2); on six independent tasks, the fixed version achieved 7/12 business successes and GRASP 6/12.

## 目录 / Repository layout

| 位置 / Path | 内容 / Contents |
|---|---|
| `docs/arxiv/` | 最终投稿文件与重放结果 / Final submission files and replay output |
| `scripts/` | 单断言重放脚本 / Single-assertion replay script |
| `docs/ecai2027/` | 排版工作文件与可编辑图片 / Working manuscript files and editable figures |
| `engine/` | Agent 执行、持久修复与论文分析 / Agent execution, persistent repair, and paper analysis |
| `host/` | Cordis 组件宿主与 QuickJS 隔离运行库 / Cordis component host and QuickJS isolation runtime |
| `config/research_selection.json` | 固定任务划分与实验条件 / Fixed task splits and experimental conditions |
| `candidates/` | 基础组件 / Base components |

历史执行与逐表统计打包在 [records-v1](https://github.com/Jonah-Wu23/gnosis-agent/releases/tag/records-v1)。单断言重放所需的 60 条冻结执行、断言定义和脚本打包在 [replay-v1](https://github.com/Jonah-Wu23/gnosis-agent/releases/tag/replay-v1)。两个压缩包都带 `MANIFEST.sha256`，可逐文件校验。本机 `experiments/` 与 `state/` 保留工作副本，离线重算直接读取它们；仓库只收录论文、分析代码和重放入口。

The execution records, replay verification, and per-table statistics ship as the [records-v1](https://github.com/Jonah-Wu23/gnosis-agent/releases/tag/records-v1) release, verifiable file by file against `MANIFEST.sha256`. Working copies stay in local `experiments/` and `state/`, which offline recalculation reads directly. The repository carries the paper and the analysis code; downloaded reference papers and build caches stay local.

## 编译论文 / Build the paper

在仓库的 `docs/arxiv/` 中执行以下命令，结果写入 `.build/gnosis.pdf`。也可将[源码包](<docs/arxiv/gnosis-arxiv.tar.gz>)解压到空目录，在该目录执行相同命令；包内文献表可供 pdfLaTeX 直接读取。

Run these commands in `docs/arxiv/`, or extract the [standalone bundle](<docs/arxiv/gnosis-arxiv.tar.gz>) to an empty directory and run them there. Both builds produce `.build/gnosis.pdf` using the bibliography supplied in the bundle.

```bash
mkdir -p .build
pdflatex --output-directory=.build -interaction=nonstopmode -halt-on-error gnosis.tex
pdflatex --output-directory=.build -interaction=nonstopmode -halt-on-error gnosis.tex
```

## 单断言重放 / Single-assertion replay

下载 [replay-v1 数据包](https://github.com/Jonah-Wu23/gnosis-agent/releases/download/replay-v1/gnosis-single-assertion-replay-v1.zip)并在仓库根目录解压，然后运行：

```bash
python scripts/single_assertion_replay.py > replay.csv
```

脚本不调用模型，输出 120 行数据加表头。输出应与 [docs/arxiv/single_assertion_replay.csv](docs/arxiv/single_assertion_replay.csv) 字节一致，SHA256 为 `09A0C38B1B84A4EC08406CDB9DFB5477A8ACA0C5DB3A1BA6C7567D8DD65E5CA4`。

Download the [replay-v1 archive](https://github.com/Jonah-Wu23/gnosis-agent/releases/download/replay-v1/gnosis-single-assertion-replay-v1.zip), extract it at the repository root, and run the command above. The script makes no model calls; it writes 120 data rows plus a header, byte-identical to the checked-in CSV.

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
