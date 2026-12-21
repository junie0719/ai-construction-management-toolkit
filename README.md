
# AI Construction Management Toolkit

Three practical AI-powered applications for construction project management, intelligent document retrieval, and procurement auditing.

Built using locally hosted language models, workflow automation, retrieval-augmented generation (RAG), and deterministic Python business logic.

**Local AI | Workflow Automation | RAG | Financial Validation | Automated Testing**


## Project Overview

| Project | Purpose | Technologies |
|---|---|---|
| [01 — AI Meeting Assistant](./01-meeting-assistant) | Automate meeting documentation and reporting | n8n, JavaScript, Ollama |
| [02 — AI Document Assistant](./02-document-assistant) | Retrieve information from construction documents | Python, LangChain, ChromaDB |
| [03 — AI Invoice Auditor](./03-invoice-auditor) | Detect procurement and billing discrepancies | Python, Pydantic, Streamlit, pytest |
| [04 — Industrial Energy Intelligence](https://github.com/junie0719/industrial-energy-intelligence) | Agentic AI analytics, operational performance monitoring, and anomaly detection | Python, LangGraph, PostgreSQL, Power BI, FastAPI |

---


## Related Enterprise AI Project — Industrial Energy Intelligence

### Agentic AI for Operational Analytics and Continuous Improvement

An independent AI-powered analytics platform that combines historical industrial energy data, machine learning, and autonomous analytical tool selection to support evidence-based operational decision-making.

### Key Features

- Local LLM deployment using Ollama and Qwen3 8B
- LangGraph agent orchestration with 10 analytical tools
- PostgreSQL integration with read-only database permissions
- Deterministic SQL calculations for operational performance metrics
- Isolation Forest-based anomaly detection
- Natural language investigations with conversational follow-up questions
- Interactive Power BI and Streamlit dashboards
- Analytical evidence and downloadable investigation reports
- FastAPI REST API integration

### Architecture

```text
Historical Industrial Energy Data
           ↓
Python Data Processing
           ↓
PostgreSQL Database
           ↓
LangGraph AI Agent + Analytical Tools
           ↓
Evidence-Based Analysis and Recommendations
           ↓
Streamlit / FastAPI / Human Review
```

Power BI connects to PostgreSQL independently for operational reporting and visualization.

### Business Value

Demonstrates an approach to integrating AI with enterprise operational data, with transferable applications in construction project performance reporting, resource utilization, cost monitoring, and continuous improvement.

**Technology Stack:** Python, PostgreSQL, SQLAlchemy, Pandas, scikit-learn, LangGraph, LangChain, Ollama, Qwen3 8B, Power BI, Streamlit, FastAPI, Plotly

[Explore Industrial Energy Intelligence →](https://github.com/junie0719/industrial-energy-intelligence)

---

## 01 — AI Meeting Assistant

### Automated Meeting Documentation

Transforms unstructured construction meeting notes into structured project management reports with action items, responsibilities, risks, and budget concerns.

![Meeting Assistant Demo](./01-meeting-assistant/meeting_assistant_demo.gif)

*Click the image to view the complete workflow.*

### Key Features

- Automated meeting note processing
- Structured executive summaries
- Action item and deadline extraction
- Project risk and budget concern identification
- Human-in-the-loop approval workflow
- Approved and rejected report handling
- Persistent report storage using n8n Data Tables

### Workflow

```text
Meeting Notes
      ↓
AI Structured Extraction
      ↓
Report Generation
      ↓
Human Review
      ↓
Approval / Rejection
      ↓
Report Storage
```

### Business Value

Reduces repetitive administrative work and helps project managers organize meeting outcomes, responsibilities, and project risks while maintaining human oversight.

**Technology Stack:** n8n, Docker, JavaScript, Ollama, Qwen 2.5 7B

[Explore Meeting Assistant →](./01-meeting-assistant)

---

## 02 — AI Document Assistant

### Intelligent Construction Document Retrieval

A local RAG application that enables construction professionals to ask natural language questions about project documentation and receive answers with source references.

[![Document Assistant](./02-document-assistant/screenshots/02_document_retrieval.png)](./02-document-assistant/screenshots/02_document_retrieval.png)

*Click the image to view the application at full resolution.*

### Key Features

- PDF document upload and indexing
- Semantic search across multiple documents
- Natural language question answering
- Source document and page references
- Persistent vector database
- Duplicate document detection
- Document deletion and index management
- Missing-information handling

### Demonstrated Use Cases

| Question Category | Demonstrated Result |
|---|---|
| Project budget | Retrieved the original $2.5 million budget |
| Construction schedule | Identified updated steel delivery information |
| Project progress | Retrieved foundation completion information |
| Missing information | Reported when requested information was unavailable |

### Architecture

```text
PDF Documents
      ↓
Text Extraction and Chunking
      ↓
Nomic Embeddings
      ↓
ChromaDB Vector Database
      ↓
Semantic Retrieval
      ↓
Local LLM Response
      ↓
Answer with Source References
```

### Business Value

Reduces the time required to manually search project manuals, progress reports, change order registers, safety reports, and meeting records.

**Technology Stack:** Python, Streamlit, LangChain, ChromaDB, Ollama, Qwen 2.5 7B, Nomic Embed Text

[Explore Document Assistant →](./02-document-assistant)

---

## 03 — AI Invoice & Purchase Order Auditor

### Intelligent Procurement Validation

Compares supplier invoices against authorized purchase orders using AI-powered document extraction and deterministic Python financial validation.
![Invoice Auditor Demo](./03-invoice-auditor/invoice_auditor_demo.gif)

[![Invoice Auditor Dashboard](./03-invoice-auditor/screenshots/01_dashboard.png)](./03-invoice-auditor/screenshots/01_dashboard.png)

*Click the image to view the financial comparison dashboard.*

### Demonstrated Audit Results

| Financial Metric | Amount |
|---|---:|
| Authorized purchase order | $26,250.00 |
| Incorrect supplier invoice | $31,447.50 |
| Subtotal discrepancy | $4,950.00 |
| Additional tax | $247.50 |
| **Total detected discrepancy** | **$5,197.50** |

### Detected Billing Discrepancies

| Issue | Excess Charge |
|---|---:|
| Incorrect steel beam pricing | $1,200.00 |
| Excess rebar quantity | $1,000.00 |
| Duplicate delivery charge | $2,000.00 |
| Unauthorized handling fee | $750.00 |

All four intentional billing discrepancies were successfully detected.

### Key Features

- Purchase order and invoice PDF upload
- AI-powered structured document extraction
- Pydantic schema validation
- Deterministic financial calculations
- Unit price and quantity validation
- Potential duplicate charge detection
- Unauthorized item detection
- Tax and total validation
- Missing-information warnings
- AI-generated executive summaries
- Downloadable audit reports and JSON results

### Architecture

```text
Purchase Order + Invoice
           ↓
     PDF Extraction
           ↓
   AI Structured JSON
           ↓
   Pydantic Validation
           ↓
    Python Audit Engine
           ↓
    Financial Dashboard
           ↓
      AI Audit Summary
           ↓
       Human Review
```

### Automated Testing

**11 out of 11 automated unit tests passed.**

[![Automated Unit Tests](./03-invoice-auditor/screenshots/06_unit_tests.png)](./03-invoice-auditor/screenshots/06_unit_tests.png)

The tests validate financial calculations, pricing discrepancies, quantity discrepancies, duplicate charges, unauthorized items, tax calculations, document references, and missing-information handling.

A financially matching invoice was also tested successfully, producing a $0.00 financial difference. Manual review remained necessary because supplier information and the purchase order reference were unavailable in the extracted data.

### Business Value

Supports procurement and accounting teams by identifying potential billing discrepancies before payment approval.

Financial calculations are performed using Python's Decimal module rather than relying on language model arithmetic.

**Technology Stack:** Python, Streamlit, PyPDF, Pydantic, Ollama, Qwen 2.5 7B, pytest

[Explore Invoice Auditor →](./03-invoice-auditor)

---

## Toolkit Architecture

```mermaid
flowchart TD
    A[Construction Project Information]

    A --> B[Meeting Notes]
    A --> C[Project Documents]
    A --> D[Procurement Documents]

    B --> E[AI Meeting Assistant]
    C --> F[AI Document Assistant]
    D --> G[AI Invoice Auditor]

    E --> H[Structured Reports]
    F --> I[Source Referenced Answers]
    G --> J[Financial Audit Findings]

    H --> K[Human Review and Decision Support]
    I --> K
    J --> K
```

The three applications address complementary construction management workflows and operate independently.

---

## Engineering Approach

### Local AI Infrastructure

All applications use locally hosted AI models through Ollama, avoiding paid cloud-based LLM APIs and reducing the need to transmit potentially sensitive documents to external AI services.

### Human-in-the-Loop Design

AI-generated information is intended to support professional decision-making rather than replace human judgment.

The Meeting Assistant includes an explicit approval workflow, while the Document Assistant and Invoice Auditor provide information for manual verification.

### Hybrid AI and Deterministic Logic

During development, limitations in language model arithmetic and information extraction were identified.

The Invoice Auditor addresses these limitations by separating responsibilities:

- **AI:** Extracts structured information and generates explanations.
- **Pydantic:** Validates the extracted data structure.
- **Python:** Performs financial calculations and business rule validation.
- **Human reviewer:** Verifies extracted information and makes final decisions.

This architecture improves the reliability and testability of financial validation.

### Transparency and Reproducibility

Sample documents, source references, structured JSON outputs, screenshots, automated tests, and setup instructions are included to support verification and reproducibility.

---

## Technical Skills Demonstrated

| Category | Skills |
|---|---|
| Artificial Intelligence | Local LLM integration, prompt engineering, structured extraction, RAG |
| Software Engineering | Python, JavaScript, modular architecture, exception handling |
| Automation | n8n, workflow design, human approval processes |
| Data Management | ChromaDB, embeddings, persistent storage, JSON processing |
| API Integration | REST APIs, Ollama API |
| Document Processing | PDF extraction, semantic retrieval, schema validation |
| Business Logic | Financial calculations, discrepancy detection, validation rules |
| Testing | pytest, automated unit testing, manual scenario testing |
| Application Development | Streamlit, interactive dashboards, report export |
| Development Tools | Docker, Git, GitHub |

---

## Technology Stack

| Technology | Application |
|---|---|
| Python | Application development and business logic |
| JavaScript | Workflow processing |
| n8n | Workflow automation |
| Docker | Local workflow hosting |
| Ollama | Local AI infrastructure |
| Qwen 2.5 7B | Language model |
| Nomic Embed Text | Document embeddings |
| LangChain | RAG implementation |
| ChromaDB | Vector database |
| Streamlit | Interactive user interfaces |
| PyPDF | PDF text extraction |
| Pydantic | Structured data validation |
| pytest | Automated software testing |

---

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Ollama
- Docker and n8n for the Meeting Assistant
- Git

### Clone the Repository

```bash
git clone https://github.com/junie0719/ai-construction-management-toolkit.git

cd ai-construction-management-toolkit
```

### Download the Local AI Models

```bash
ollama pull qwen2.5:7b
ollama pull nomic-embed-text
```

The embedding model is required for the Document Assistant.

### Individual Project Setup

Each project contains its own installation instructions, implementation files, sample inputs, and demonstration screenshots.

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

The applications were evaluated using fictional construction project records, meeting notes, purchase orders, and supplier invoices.

| Test Scenario | Demonstrated Result |
|---|---|
| Meeting report generation | Successful execution |
| Human approval workflow | Successful execution |
| Report storage | Successful execution |
| Document retrieval | Relevant information retrieved |
| Missing document information | Missing-information response demonstrated |
| Invoice discrepancy detection | All four intentional discrepancies detected |
| Financial calculation accuracy | $5,197.50 discrepancy correctly calculated |
| Financially matching invoice | $0.00 financial difference |
| Automated audit engine tests | 11/11 passed |

Automated unit tests validate the deterministic audit engine independently of AI extraction accuracy.

---



## About

Developed as an independent software engineering and applied AI portfolio project to explore practical business applications of artificial intelligence in the construction industry.

The project emphasizes local AI infrastructure, workflow automation, software reliability, information transparency, and human oversight.

All demonstration documents and project records are fictional and intended for development and testing purposes.

