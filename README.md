
# AI Construction Management Toolkit

A collection of AI-powered applications designed to improve construction project management, document accessibility, procurement auditing, and operational efficiency.

The toolkit explores how local large language models, workflow automation, retrieval-augmented generation (RAG), and deterministic software engineering can address practical business challenges in the construction industry.

All applications use locally hosted AI models through Ollama, without requiring paid cloud-based LLM APIs.

---

## Project Overview

| Project | Business Application | Core Technologies |
|---|---|---|
| [01 — AI Meeting Assistant](./01-meeting-assistant) | Meeting documentation and action item extraction | n8n, Ollama, JavaScript |
| [02 — AI Document Assistant](./02-document-assistant) | Intelligent construction document retrieval | Python, LangChain, ChromaDB, Streamlit |
| [03 — AI Invoice & Purchase Order Auditor](./03-invoice-auditor) | Procurement validation and financial discrepancy detection | Python, Pydantic, PyPDF, Streamlit, pytest |

---

## 01 — AI Meeting Assistant

An automated workflow that transforms unstructured construction meeting notes into structured project management reports.

![Meeting Assistant Workflow](./01-meeting-assistant/screenshots/01_workflow_overview.png)

### Features

- Automated meeting note processing
- Executive summary generation
- Action item and responsibility extraction
- Project risk identification
- Budget concern extraction
- Human-in-the-loop approval workflow
- Approved and rejected report handling
- Persistent report storage using n8n Data Tables

### Workflow

Meeting Notes → AI Structured Extraction → Report Generation → Human Review → Approval or Rejection → Report Storage

### Business Value

Reduces repetitive administrative work and helps project teams organize meeting outcomes, responsibilities, deadlines, and potential risks.

The human review stage ensures that AI-generated information can be checked before being accepted into the reporting workflow.

**Technologies:** n8n, Docker, Ollama, Qwen 2.5 7B, JavaScript, JSON

[View Project Documentation](./01-meeting-assistant)

---

## 02 — AI Document Assistant

A local retrieval-augmented generation application that allows users to ask natural language questions about construction project documents.

![Document Assistant](./02-document-assistant/screenshots/02_document_retrieval.png)

### Features

- PDF document upload and indexing
- Semantic document search
- Natural language question answering
- Source document and page references
- Persistent vector database
- Duplicate document detection
- Indexed document management
- Missing-information handling

### Architecture

PDF Documents → Text Extraction → Text Chunking → Embeddings → Vector Database → Semantic Retrieval → AI Response

### Demonstrated Use Cases

- Retrieving original project budget information
- Identifying updated construction schedules
- Reviewing project progress
- Searching construction meeting records
- Handling questions when information is unavailable

### Business Value

Helps construction professionals retrieve relevant information from project documentation without manually searching through multiple PDF files.

Source references improve transparency and allow users to verify AI-generated responses against original documents.

**Technologies:** Python, Streamlit, LangChain, ChromaDB, Ollama, Qwen 2.5 7B, Nomic Embed Text

[View Project Documentation](./02-document-assistant)

---

## 03 — AI Invoice & Purchase Order Auditor

An AI-assisted procurement auditing application that compares supplier invoices against authorized purchase orders and identifies potential billing discrepancies.

![Invoice Auditor](./03-invoice-auditor/screenshots/02_discrepancy_detection.png)

### Features

- Purchase order and invoice PDF upload
- AI-powered structured document extraction
- Pydantic schema validation
- Deterministic financial calculations
- Unit price discrepancy detection
- Quantity discrepancy detection
- Potential duplicate charge detection
- Unauthorized item detection
- Tax and total validation
- Missing-information warnings
- AI-generated audit summaries
- Downloadable audit reports and JSON results
- Automated unit testing

### Architecture

PDF Documents → AI Structured Extraction → Schema Validation → Python Audit Engine → Audit Dashboard → AI Summary → Human Review

### Demonstrated Results

| Metric | Result |
|---|---:|
| Authorized purchase order total | $26,250.00 |
| Incorrect invoice total | $31,447.50 |
| Detected subtotal discrepancy | $4,950.00 |
| Additional tax | $247.50 |
| Total detected financial discrepancy | $5,197.50 |
| Intentional billing discrepancies detected | 4/4 |
| Correct invoice financial difference | $0.00 |
| Automated unit tests passed | 11/11 |

The application successfully identified incorrect steel beam pricing, excess rebar quantities, a duplicate delivery charge, and an unauthorized handling fee.

The financially matching invoice still required manual review because supplier information and the purchase order reference were unavailable in the extracted data.

![Automated Unit Tests](./03-invoice-auditor/screenshots/06_unit_tests.png)

### Business Value

Supports procurement and accounting teams by identifying potential billing discrepancies before payment approval.

Unlike an LLM-only approach, financial calculations and comparison logic are handled by deterministic Python code using the Decimal module.

**Technologies:** Python, Streamlit, PyPDF, Pydantic, Ollama, Qwen 2.5 7B, pytest

[View Project Documentation](./03-invoice-auditor)

---

## Toolkit Architecture

The three applications address complementary construction management workflows.

```mermaid
flowchart TD
    A[Construction Project Information]

    A --> B[Meeting Notes]
    A --> C[Project Documents]
    A --> D[Procurement Documents]

    B --> E[AI Meeting Assistant]
    C --> F[AI Document Assistant]
    D --> G[AI Invoice Auditor]

    E --> H[Structured Reports and Action Items]
    F --> I[Document Answers and Source References]
    G --> J[Financial Validation and Audit Findings]

    H --> K[Human Review and Decision Support]
    I --> K
    J --> K
```

The applications are independently runnable prototypes. The diagram represents their complementary business roles rather than a fully integrated production system.

---

## Technical Skills Demonstrated

### Artificial Intelligence

- Local large language model integration
- Prompt engineering
- Structured AI output
- Retrieval-augmented generation
- Semantic search and embeddings
- AI-assisted information extraction
- AI-generated business reporting

### Software Engineering

- Python application development
- JavaScript programming
- Modular software architecture
- REST API integration
- Schema and input validation
- Exception handling
- Deterministic business logic
- Financial precision using Decimal
- Automated unit testing

### Automation and Data Management

- n8n workflow automation
- Human-in-the-loop approval workflows
- Docker-based development
- Persistent data storage
- Vector database management
- PDF processing
- Structured JSON data processing

### User Interface Development

- Interactive Streamlit applications
- Document upload interfaces
- Financial comparison dashboards
- Audit findings visualization
- Report generation and export

---

## Engineering Decisions

### 1. Local AI Processing

The toolkit uses Ollama to run AI models locally, reducing reliance on external AI services and avoiding paid LLM API requirements.

Local processing is particularly relevant when working with potentially sensitive construction, financial, and contractual information.

### 2. Human-in-the-Loop Verification

AI-generated information is treated as decision support rather than an authoritative replacement for professional judgment.

The Meeting Assistant includes an explicit approval workflow, while the Document Assistant and Invoice Auditor provide information for human verification.

### 3. Separation of AI and Deterministic Logic

During development, limitations in language model arithmetic and information extraction were identified.

The Invoice Auditor addresses these limitations through a hybrid architecture:

- AI extracts structured information from documents.
- Pydantic validates the extracted data structure.
- Python performs financial calculations and comparisons.
- AI summarizes the audit engine's findings.
- Human reviewers verify the original documents and results.

This separation improves the reliability and testability of financial validation.

### 4. Transparency and Reproducibility

The applications provide source references, structured outputs, audit findings, sample documents, screenshots, and project documentation to support verification and reproducibility.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and business logic |
| JavaScript | Workflow processing and report generation |
| n8n | Workflow automation |
| Docker | Local workflow hosting |
| Ollama | Local AI model execution |
| Qwen 2.5 7B | Language model |
| Nomic Embed Text | Document embeddings |
| LangChain | RAG application components |
| ChromaDB | Vector storage and retrieval |
| Streamlit | Interactive application interfaces |
| PyPDF | PDF text extraction |
| Pydantic | Structured data validation |
| pytest | Automated software testing |
| Git and GitHub | Version control and documentation |


```

The embedding model is required for the Document Assistant.

Each project contains its own setup instructions, dependencies, sample inputs, and demonstration screenshots.

- [Meeting Assistant Setup](./01-meeting-assistant)
- [Document Assistant Setup](./02-document-assistant)
- [Invoice Auditor Setup](./03-invoice-auditor)

---

## Repository Structure

```text
ai-construction-management-toolkit/
│
├── 01-meeting-assistant/
│   ├── Workflow configuration
│   ├── Sample meeting notes
│   ├── Screenshots
│   └── README.md
│
├── 02-document-assistant/
│   ├── Python application
│   ├── RAG implementation
│   ├── Sample construction documents
│   ├── Screenshots
│   └── README.md
│
├── 03-invoice-auditor/
│   ├── app.py
│   ├── extractor.py
│   ├── audit_engine.py
│   ├── requirements.txt
│   ├── sample_documents/
│   ├── tests/
│   ├── screenshots/
│   └── README.md
│
├── .gitignore
├── LICENSE
└── README.md
```

---

## Testing and Evaluation

The toolkit was evaluated using fictional construction project records, meeting notes, purchase orders, and supplier invoices.

Testing included:

- Meeting report generation and approval workflow execution
- Construction document retrieval and source referencing
- Missing-information handling
- Schedule and progress information retrieval
- Invoice financial discrepancy detection
- Duplicate charge detection
- Tax and total validation
- Automated unit testing of procurement audit logic

The Invoice Auditor passed all 11 automated unit tests.

These tests validate the deterministic audit engine independently of the language model. AI extraction and generated responses remain subject to manual verification.

---



## About This Project

This toolkit was developed as an independent software engineering and applied AI portfolio project.

The objective was to explore practical applications of artificial intelligence in construction management while emphasizing workflow automation, software reliability, information transparency, and human oversight.

All demonstration documents and project records are fictional and intended for development and testing purposes.


