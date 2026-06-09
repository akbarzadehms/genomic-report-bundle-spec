# Report Bundle Architecture

Created by: Mahdi Akbarzadeh

## Purpose

The `report_data_bundle` is a structured interface between analysis pipelines and report rendering.

The main purpose is to prevent final reports from being generated directly from raw computational outputs without QC, harmonization, module status, uncertainty, and limitation checks.

## Design goals

- Reproducibility
- Auditability
- Modular reporting
- Clear render decision logic
- Separation of computation and presentation
- Explicit limitation and uncertainty reporting

## Recommended workflow

```text
Analysis pipeline
→ normalized tables
→ report_data_bundle
→ bundle validator
→ renderer
→ final report
```

## Render decision model

The final renderer should check `render_decision/render_decision.tsv`.

Recommended modes:

| Mode | Meaning |
|---|---|
| `FULL` | Full report rendering is allowed |
| `LIMITED` | Report can be rendered with explicit limitations |
| `TECHNICAL_ONLY` | Only a technical demonstration or internal report should be rendered |
| `BLOCKED` | Final report rendering is not allowed |

## Module status model

Each module should have a status:

| Status | Meaning |
|---|---|
| `PASS` | Module is reportable |
| `WARN` | Module is reportable with limitations |
| `SKIP` | Module was not attempted or is not applicable |
| `FAIL` | Module output is not reportable |
| `BLOCK` | Module blocks final report rendering |

## Important note

This repository uses synthetic data only. It does not provide clinical recommendations.
