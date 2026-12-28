# Long Haul tools research intake, 28 December 2026

The [source audit](long-haul-tools-intake-audit-2026-12-28.json) adds fourteen works to the [canonical registry](works.jsonl), KWRK-000437 through KWRK-000450. It extends the [earlier Long Haul intake](long-haul-intake-2026-12-28.md) with papers selected for the next experiment after [the guided retrieval baseline](https://github.com/pH34r-pH/long-haul/commit/12739859dc734083260cb3a7240cdfa59f18a19d).

Thirteen rows identify a versioned arXiv source and the SHA-256 of its retained PDF. The [arXiv collection](../../arxiv/) also retains the corresponding metadata. Five rows link proceedings records matched by title and authors. The remaining Work, StructureBench, links to the original IJCAI proceedings and DOI. Only arXiv revisions are retained locally. The preprint and proceedings can differ.

## Questions for the experiment

| Question | Reading path | What to check separately |
| --- | --- | --- |
| Can a compact model select an expression and let a host evaluate it? | [PAL](../../arxiv/2211.10435.pdf), [Program of Thoughts](../../arxiv/2211.12588.pdf), [FinQA](../../arxiv/2109.00122.pdf), [Faithful CoT](../../arxiv/2301.13379.pdf), [ARCHER](../../arxiv/2611.18494.pdf) | Compare selected operands, operation order, evaluated value and the value actually written. Include division boundaries and mistaken source values. |
| When should the model skip calculation? | [WTU-EVAL](../../arxiv/2407.12823.pdf), [When2Call](../../arxiv/2504.18851.pdf), [Constraint Tax](../../arxiv/2606.25605.pdf) | Include plain lookup, missing evidence and cases where no available operation applies. Count unnecessary calls as well as omissions. |
| Which parts of generation need a grammar? | [Grammar-constrained decoding](../../arxiv/2305.13971.pdf), [ToolDec](../../arxiv/2310.07075.pdf), [CRANE](../../arxiv/2502.09061.pdf), [StructureBench](https://ijcai.org/proceedings/2026/267) | Compare constrained final edits against constrained tool calls with the same input, model and total output limit. Count malformed output, legal but incorrect answers and budget exits. |
| Does a valid edit solve the task? | [Repilot](../../arxiv/2309.00608.pdf) | Distinguish JSON validity, target and match validity, language validity and acceptance by independent checks. |

For [Training Verifiers](../../arxiv/2110.14168.pdf), ask whether independent checking can distinguish a correct candidate from a plausible error when multiple answers fit the format.

These questions motivate tests. The intake creates no accepted claims, article, adoption record or source-use permission. Follow the [source review procedure](../AGENTS.md) before downstream use.
