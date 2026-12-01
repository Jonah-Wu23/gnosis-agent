# arXiv 投稿文件 / arXiv submission files

**When Evaluation Prevents Learning: Functional Accumulation in Self-Evolving Agents**

Zonghe Wu, Hanqi Liu, Shuyuan Luo, Yutian You · University College Dublin & Chang'an University

[完整预印本](Zonghe_Wu_GNOSIS_Research_Preprint.pdf)为当前定稿。[压缩旧版](<Zonghe_Wu_GNOSIS_Research_Preprint_under3MB_旧版.pdf>)保留上一版内容。[arXiv 上传包](gnosis-arxiv.tar.gz)内的正文入口为 `gnosis.tex`，附录为 `appendix.tex`。

The [full preprint](Zonghe_Wu_GNOSIS_Research_Preprint.pdf) is the current version. The [archived compressed PDF](<Zonghe_Wu_GNOSIS_Research_Preprint_under3MB_旧版.pdf>) retains the previous version. The [arXiv source bundle](gnosis-arxiv.tar.gz) contains `gnosis.tex` and `appendix.tex`.

正文直接读取 `gnosis.bbl`。`references.bib` 保留可编辑文献库，修改文献后需同步生成 `gnosis.bbl`。上传包把四幅定稿插图和 ECAI 模板依赖放在归档根目录，可解包后独立编译。

The manuscript reads `gnosis.bbl` directly. `references.bib` preserves the editable bibliography; bibliography edits require regenerating `gnosis.bbl`. The upload bundle places all four final figures and the ECAI template dependencies at its root for independent compilation.

可在当前目录或上传包解压目录编译两次，输出到 `.build/gnosis.pdf`：

Compile twice from this directory or the extracted bundle. The output is `.build/gnosis.pdf`:

```bash
mkdir -p .build
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=.build gnosis.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=.build gnosis.tex
```

研究代码与分析入口见[仓库说明](../../README.md)，执行记录见 [records-v1](https://github.com/Jonah-Wu23/gnosis-agent/releases/tag/records-v1)。

See the [repository README](../../README.md) for research code and analysis commands, and [records-v1](https://github.com/Jonah-Wu23/gnosis-agent/releases/tag/records-v1) for the execution records.
