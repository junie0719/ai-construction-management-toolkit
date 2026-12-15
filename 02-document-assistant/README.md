
# AI Construction Document Assistant

A locally deployed AI-powered document assistant designed to help construction professionals retrieve, summarize, and analyze project information using natural language queries.

The application uses Retrieval-Augmented Generation (RAG) to generate document-grounded responses with traceable source references while reducing reliance on external AI services.

## Project Objectives

- Reduce time spent manually searching construction documents.
- Provide centralized access to project information.
- Support construction progress, schedule, and budget analysis.
- Improve transparency through document-level and page-level citations.
- Explore privacy-conscious AI deployment using local language models.

## Key Features

- PDF document ingestion and processing
- Natural language question-answering
- Cross-document information retrieval
- Semantic similarity search
- Persistent vector database storage
- Page-level citations and expandable source references
- SHA-256 duplicate document detection
- Document deletion and index management
- Missing-information handling
- Interactive Streamlit dashboard
- Fully local AI inference using Ollama

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | User interface |
| LangChain | RAG pipeline and document processing |
| Ollama | Local AI deployment |
| Qwen 2.5 7B | Language model |
| Nomic Embed Text | Text embeddings |
| ChromaDB | Persistent vector database |
| PyPDF | PDF text extraction |
| SHA-256 | Duplicate document detection |

## System Architecture

```mermaid
flowchart TD
    A[PDF Documents] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[Nomic Embeddings]
    D --> E[(ChromaDB)]
    F[User Question] --> G[Semantic Search]
    E --> G
    G --> H[Retrieved Context]
    H --> I[Qwen 2.5 LLM]
    I --> J[Generated Response]
    H --> K[Source References]
    J --> L[Streamlit Interface]
    K --> L
```

Documents are extracted, divided into overlapping text chunks, converted into embeddings, and stored in ChromaDB.

When a user submits a question, relevant document chunks are retrieved and provided to the local language model. The generated response is displayed alongside supporting document references for human verification.

## Development and Iterative Improvements

The application was developed through multiple iterations involving implementation, testing, failure analysis, and refinement.

### 1. Initial RAG Implementation

The initial prototype established PDF processing, semantic retrieval, vector storage, and local language model integration using a single construction project manual.

### 2. Document Management

The application was expanded to support multiple documents, persistent indexing, SHA-256 duplicate detection, filename conflict detection, and individual document deletion.

### 3. Response Grounding

Prompt instructions were refined to encourage document-grounded answers, relevant citations, and explicit acknowledgment of missing information.

Expandable source references were introduced to allow users to inspect retrieved evidence directly.

### 4. Retrieval Optimization

Initial testing revealed that retrieving only four document chunks frequently excluded important information required for complex questions.

The retrieval depth was increased from four to ten chunks, improving information coverage in selected tests.

| Metric | Initial Prototype | Revised Prototype |
|---|---:|---:|
| Indexed documents | 1 | 5 |
| Indexed chunks | 1 | 41 |
| Retrieval depth | 4 | 10 |
| Testing scope | Single document | Multiple documents |

Increasing retrieval depth improved access to supporting records but also introduced additional context and potential reasoning challenges.

### 5. Complex Reasoning and Failure Analysis

The system was tested against conflicting historical forecasts, revised budgets, change order statuses, and construction dependencies.

Testing revealed that retrieving relevant information does not guarantee accurate numerical reasoning. Complex financial calculations remained inconsistent despite broader retrieval coverage.

This identified structured data extraction, retrieval reranking, and deterministic calculations as important future improvements.

### 6. User Interface Refinement

The interface was improved with document management controls, indexing statistics, duplicate upload warnings, deletion confirmation, expandable citations, and system information.

## Application Demonstration

### Application Dashboard

Centralized document management, indexing statistics, and local AI deployment information.

![Dashboard](screenshots/01_dashboard.png)

### Document Retrieval and Question Answering

Retrieval of construction project information with supporting source references and duplicate document detection.

![Document Retrieval](screenshots/02_document_retrieval.png)

### Missing-Information Handling

The assistant acknowledges unavailable information rather than inventing an answer in this demonstration.

![Missing Information](screenshots/03_missing_information.png)

### Cross-Document Schedule Analysis

Identification of updated steel delivery forecasts, historical schedule changes, and potential construction delays.

![Schedule Analysis](screenshots/04_schedule_analysis.png)

### Construction Progress Analysis

Summarization of foundation progress, upcoming milestones, and construction activity dependencies.

![Progress Analysis](screenshots/05_progress_analysis.png)

## Demonstration Dataset

The application was tested using a fictional commercial construction project called Riverside Commercial Development.

| Document | Contents |
|---|---|
| Project Manual | Project overview, budget, personnel, and schedule |
| Change Order Register | Approved, pending, and rejected changes |
| Daily Progress Report | Construction progress and milestones |
| Safety Inspection Report | Safety findings and corrective actions |
| Site Meeting Notes | Project decisions and coordination |

All documents contain synthetic information created for development and demonstration purposes.

## Testing and Evaluation

| Test Scenario | Observed Result |
|---|---|
| Basic document question-answering | Successful |
| Duplicate document detection | Successful |
| Missing-information handling | Successful in demonstrated test |
| Cross-document retrieval | Demonstrated |
| Historical forecast comparison | Successful in selected tests |
| Construction progress analysis | Successful in selected tests |
| Complex financial calculations | Inconsistent |
| Comprehensive safety analysis | Requires improvement |

Testing was conducted manually using representative construction management questions. No formal quantitative accuracy benchmark was performed.

## Installation

### Prerequisites

- Python 3.10+
- Ollama
- Sufficient hardware resources for local AI inference

### Clone the Repository

```bash
git clone https://github.com/junie0719/ai-construction-management-toolkit.git
cd ai-construction-management-toolkit/02-document-assistant
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Download AI Models

```bash
ollama pull qwen2.5:7b
ollama pull nomic-embed-text
```

### Run the Application

Ensure Ollama is running, then execute:

```bash
streamlit run app.py
```

Upload the sample PDF documents, select Process Documents, and begin asking questions.



## Skills Demonstrated

Python, applied artificial intelligence, RAG, LLM integration, prompt engineering, vector databases, semantic search, document processing, data integrity, frontend development, software testing, and iterative system improvement.

