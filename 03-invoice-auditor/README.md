
# AI Invoice & Purchase Order Auditor

Project 03 | AI Construction Management Toolkit

A local AI-assisted procurement auditing application that compares supplier invoices against purchase orders, identifies potential billing discrepancies, and generates preliminary audit reports for human review.

## Overview

Construction procurement teams must verify quantities, prices, taxes and authorized charges before approving invoices. This prototype combines structured AI document extraction with deterministic Python validation to support that process.

![Discrepancy detection](screenshots/02_discrepancy_detection.png)

## Features

- Upload text-based PDF purchase orders and invoices or select built-in sample documents.
- Extract structured document data using a local Qwen 2.5 7B model and Pydantic.
- Detect incorrect unit prices, quantity differences, potential duplicate charges, unauthorized items and missing items.
- Validate line totals, subtotals, tax and final totals using Python Decimal arithmetic.
- Flag missing or mismatched supplier information, currency and purchase order references.
- Display financial comparisons, prioritized findings and extracted JSON.
- Generate AI-assisted executive summaries from audit results.
- Export preliminary audit reports as text or JSON.

## Architecture

```mermaid
flowchart TD
    A[Purchase order PDF] --> C[PyPDF text extraction]
    B[Invoice PDF] --> C
    C --> D[Ollama Qwen structured extraction]
    D --> E[Pydantic schema validation]
    E --> F[Deterministic Python audit engine]
    F --> G[Streamlit dashboard]
    F --> H[AI executive summary]
    G --> I[Human review and report export]
    H --> I
```

The language model extracts information and explains findings. Python performs financial calculations and applies audit rules. Schema validation ensures consistent structure but does not guarantee extraction accuracy.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Audit rules and financial validation |
| Decimal | Monetary arithmetic |
| Streamlit | Interactive interface |
| PyPDF | PDF text extraction |
| Ollama / Qwen 2.5 7B | Local AI extraction and summaries |
| Pydantic | Structured data validation |
| Requests | Local Ollama API integration |
| Pytest | Automated unit testing |

## Project Structure

```text
03-invoice-auditor/
├── app.py
├── extractor.py
├── audit_engine.py
├── requirements.txt
├── README.md
├── sample_documents/
│   ├── purchase_order.pdf
│   ├── invoice_correct.pdf
│   └── invoice_discrepancies.pdf
├── tests/
│   └── test_audit_engine.py
└── screenshots/
    ├── 01_dashboard.png
    ├── 02_discrepancy_detection.png
    ├── 03_audit_findings.png
    ├── 04_ai_summary.png
    ├── 05_correct_invoice.png
    └── 06_unit_tests.png
```

## Installation and Usage

Prerequisites: Python 3.10 or newer, Git and [Ollama](https://ollama.com/).

```powershell
git clone https://github.com/junie0719/ai-construction-management-toolkit.git
cd ai-construction-management-toolkit/03-invoice-auditor
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ollama pull qwen2.5:7b
python -m streamlit run app.py
```

Ensure Ollama is running locally on port 11434. Open the local URL displayed by Streamlit (normally http://localhost:8501).

Select sample documents or upload your own text-based PDFs. Set the expected tax rate, run the audit, inspect the extracted data and findings, and optionally generate an AI summary or export a report.

## Sample Documents and Demonstration Results

The included sample PDFs contain synthetic construction procurement data.

| Metric | Financially matching invoice | Invoice with discrepancies |
|---|---:|---:|
| Purchase order total | $26,250.00 | $26,250.00 |
| Invoice total | $26,250.00 | $31,447.50 |
| Subtotal difference | $0.00 | $4,950.00 |
| Tax difference | $0.00 | $247.50 |
| Total difference | $0.00 | $5,197.50 |
| Audit findings | 2 | 7 |
| High-priority findings | 0 | 5 |

The discrepancy scenario detected all four intentionally introduced billing problems:

| Billing problem | Excess amount before tax |
|---|---:|
| Steel beam unit price | $1,200.00 |
| Excess rebar quantity | $1,000.00 |
| Duplicate delivery charge | $2,000.00 |
| Unauthorized handling fee | $750.00 |
| **Total** | **$4,950.00** |

The seven findings include two missing-information warnings and overlapping duplicate/quantity findings for delivery. The financially matching invoice still requires review because the extracted supplier and purchase order reference information is incomplete.

## Automated Testing

```powershell
python -m pytest tests -v
```

**Observed result: 11 passed in 0.05 seconds.**

Tests cover matching invoices, incorrect prices, excess quantities, duplicate charges, unauthorized items, incorrect tax, incorrect references, incorrect line totals, missing items, missing supplier information and combined discrepancies. These tests use structured fixtures and run independently of Ollama; they do not establish general PDF extraction accuracy.

![Automated tests](screenshots/06_unit_tests.png)

## Application Screenshots

### Dashboard
![Dashboard](screenshots/01_dashboard.png)

### Financially matching invoice
![Matching financial values](screenshots/05_correct_invoice.png)

### Missing-information warnings
![Audit findings](screenshots/03_audit_findings.png)

### AI executive summary
![AI summary](screenshots/04_ai_summary.png)


## Sample Audit Results

The application supports exporting audit results in both human-readable text and structured JSON formats.

The following sample outputs demonstrate the application's reporting capabilities using fictional construction procurement documents.

| File | Description |
|---|---|
| [Invoice Audit Report](./sample_results/invoice_audit_report.txt) | Human-readable audit report containing financial comparisons, detected discrepancies, and audit findings. |
| [Invoice Audit Results (JSON)](./sample_results/invoice_audit_results.json) | Structured audit results suitable for further processing, system integration, and automated reporting. |

### Business Applications

- Procurement and accounting review
- Financial discrepancy reporting
- Audit record management
- Integration with existing business systems
- Human verification before payment approval

These sample outputs allow users to inspect the application's generated results without installing or running the software.


## Engineering Decisions

- Separate AI extraction from financial calculations to reduce reliance on language-model arithmetic.
- Preserve repeated invoice lines for duplicate detection.
- Expose structured extraction results for transparency and manual verification.
- Use local model inference rather than sending document contents to an external AI API.
- Require human review instead of automatically authorizing payment.


