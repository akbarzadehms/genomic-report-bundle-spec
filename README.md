# Genomic Report Bundle Specification

**A lightweight specification for auditable, reproducible, and clinically cautious genomic report generation.**

Created by: **Mahdi Akbarzadeh**

---

## Why this project matters

Genomic reports should not be rendered directly from raw analysis outputs.

A scientific-grade reporting workflow needs an intermediate layer that records:

- What data were analyzed
- What passed or failed quality control
- Which genome build and variant identifiers were used
- How variants and alleles were harmonized
- Which analysis modules were reportable
- Which modules were skipped, downgraded, or blocked
- What uncertainty and limitations remain
- Whether final report rendering is allowed

This repository proposes a minimal `report_data_bundle` architecture for genomic reporting systems, including PRS, pharmacogenomics, ancestry/contextual population structure, and genotype QC workflows.

---

## Core idea

```text
Genotype / sequencing-derived input
→ input validation
→ genotype QC
→ build and allele harmonization checks
→ module-specific analysis
→ uncertainty and limitation checks
→ report_data_bundle
→ HTML / PDF / API-ready report
```

The report renderer should consume only validated bundle files, not raw internal pipeline outputs.

---

## Repository structure

```text
genomic-report-bundle-spec/
├── README.md
├── LICENSE
├── CITATION.cff
├── CHANGELOG.md
├── schema/
├── examples/
│   ├── report_data_bundle/
│   └── demo_report/
├── scripts/
│   └── validate_bundle.py
├── docs/
│   └── report_bundle_architecture.md
└── tests/
```

---

## Bundle layout

```text
report_data_bundle/
├── manifest/
├── qc/
├── overlap/
├── harmonization/
├── module_status/
├── prs/
├── pgx/
├── ancestry/
├── uncertainty/
├── limitations/
├── figures/
├── tables/
├── render_decision/
└── logs/
```

---

## Required files in the minimal bundle

| File | Purpose |
|---|---|
| `manifest/customer_input_manifest.tsv` | Records input data type, declared genome build, and sample-level metadata safety status |
| `qc/qc_status.tsv` | Summarizes genotype/input QC |
| `harmonization/harmonization_status.tsv` | Summarizes build, allele, and variant harmonization readiness |
| `module_status/module_status_table.tsv` | Records status of each reporting module |
| `uncertainty/uncertainty_block.tsv` | Records major uncertainty sources |
| `limitations/limitations_block.tsv` | Records report limitations and non-claim statements |
| `render_decision/render_decision.tsv` | States whether final report rendering is allowed |

---

## Quick start

Validate the example bundle:

```bash
python scripts/validate_bundle.py \
  --bundle examples/report_data_bundle \
  --out examples/report_data_bundle/logs/bundle_validation_report.tsv
```

Expected result:

```text
Overall status: PASS
```

---

## Example output

A static demo report is available at:

```text
examples/demo_report/demo_report.html
```

This report uses synthetic demonstration data only.

---

## Status labels

Recommended status labels:

| Status | Meaning |
|---|---|
| `PASS` | Module or check is reportable |
| `WARN` | Reportable with explicit limitation |
| `SKIP` | Not attempted or not applicable |
| `FAIL` | Not reportable |
| `BLOCK` | Blocks final rendering |

---

## Scientific reporting principles

This specification follows five principles:

1. Never hide QC status.
2. Never render unsupported claims.
3. Never infer clinical validity from computation alone.
4. Always separate computation from reporting.
5. Always record uncertainty, limitations, and render decisions.

---

## Portfolio relevance

This repository is part of a public technical portfolio focused on:

- Genotype QC and harmonization
- Genomic report architecture
- Pharmacogenomics reporting
- PRS validation
- Ancestry uncertainty
- Bioinformatics SaaS infrastructure

---

## Created by

Mahdi Akbarzadeh
