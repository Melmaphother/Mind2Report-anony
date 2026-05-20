# Human Evaluation Scoring Rubric

This document describes the scoring rules for human annotators when evaluating generated commercial research reports. Each report is scored on **four dimensions** (Quality, Reliability, Coverage, and Overall), using a **1–5** scale. The Overall score should reflect holistic usability, not a simple average of the other three unless your project guidelines say otherwise.

## Evaluation Dimensions

| Dimension | What to assess |
| --- | --- |
| **Quality** | Depth, completeness, structure, and professional logic of the report content. |
| **Reliability** | Factual accuracy, citation validity, and absence of contradictions or fabrication. |
| **Coverage** | Diversity and depth of sources; whether evidence goes beyond shallow or single-domain retrieval. |
| **Overall** | Whether the report is directly usable in practice (edit effort vs. discard). |

## Detailed Scoring Rubric

| Score | Quality | Reliability | Coverage | Overall |
| :---: | --- | --- | --- | --- |
| **5** | Content is extremely detailed and covers all keypoints with professional logic. | Facts are accurate and supported by authoritative sources without contradictions. | Sources are diverse covering multiple domains with deep insight. | Perfect and directly usable. |
| **4** | Content is complete and answers core questions with sound structure. | No obvious factual errors exist and most citations are valid. | Sources are rich and show integration beyond simple stacking. | Excellent with minor edits needed. |
| **3** | Content covers partial keypoints but the structure feels loose. | Minor non-critical hallucinations or dead links exist. | Sources are limited to general knowledge bases like Wikipedia. | Acceptable but requires supplementation. |
| **2** | Content misses important information and lacks logical flow. | Key factual errors or contradictions are present. | Content relies on first-page search summaries and lacks depth. | Poor and barely usable. |
| **1** | Content is incoherent or completely irrelevant. | The report contains severe fabrications and offers no valid information. | There are almost no valid information sources. | Unusable garbage. |

## Annotator Guidelines

### Before scoring

1. Read the **full report** (including citations, tables, and figures) before assigning any score.
2. Keep the **original user query / task** in view; scores reflect fit to the assigned commercial research task, not general writing quality alone.
3. When in doubt between two adjacent scores (e.g., 3 vs. 4), choose the **lower** score if a dimension clearly fails the higher bar.

### Per-dimension tips

**Quality**

- Check whether major sub-questions implied by the query are answered, not only whether the text is long.
- Penalize weak structure (missing sections, abrupt jumps, redundant filler) even if individual sentences read well.

**Reliability**

- Spot-check several citations: URL resolves, title/content matches the claim, and dates align with temporal claims.
- Distinguish **minor** issues (one dead link, small unsupported detail) from **key** errors (wrong numbers, reversed comparisons, fabricated entities).

**Coverage**

- Prefer reports that combine **multiple source types** (industry reports, news, filings, technical docs) over a single generic encyclopedia-style source.
- “Stacking” many citations without synthesis should not receive a 4 or 5 on Coverage.

**Overall**

- Ask: *Could a decision-maker use this with light editing, or would they need to redo research?*
- A report can score moderately on Quality but low on Overall if fabrications make it unsafe to use.

### Consistency

- Use the **same rubric** across all systems and baselines in a batch.
- Do not curve scores relative to other reports in the same session unless the study protocol explicitly requires comparative ranking.
- Record brief **free-text notes** when giving 1 or 2, or when Reliability and Overall diverge by two or more points.

## Related

- Evaluation framework: **QRC-Eval** (Quality, Reliability, Coverage) as described in the project README.
- Table source: human evaluation protocol (`tab:5` in the paper).
