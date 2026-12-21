
# 04 — Industrial Energy Intelligence

## Agentic AI for Manufacturing Analytics and Continuous Improvement

An end-to-end AI-powered analytics platform that integrates historical industrial energy data, machine learning, local language models, and autonomous analytical tool selection to support evidence-based operational decision-making.

The platform enables users to investigate operational performance, identify unusual energy consumption patterns, compare reporting periods, and generate actionable recommendations through natural language conversations.

**Agentic AI | Machine Learning | Enterprise Data Integration | Business Intelligence | REST API**

---

## Application Overview

[![Industrial Energy Intelligence](./screenshots/02_streamlit_dashboard.png)](./screenshots/02_streamlit_dashboard.png)

*Click the image to view the application at full resolution.*

The platform combines five major components:

| Component | Purpose |
|---|---|
| Data Engineering | Clean, transform, and prepare historical industrial data |
| PostgreSQL Database | Store and query structured operational measurements |
| Machine Learning | Identify unusual energy consumption patterns |
| Agentic AI | Select analytical tools and generate evidence-based investigations |
| Business Intelligence | Visualize operational performance and historical trends |

---

## Key Features

- Local LLM deployment using Ollama and Qwen3 8B
- LangGraph agent orchestration
- Autonomous selection of 10 analytical tools
- PostgreSQL integration with read-only database permissions
- Deterministic SQL-based performance calculations
- Isolation Forest machine learning anomaly detection
- Historical baseline comparison
- Natural language operational investigations
- Multi-turn conversational analysis
- Supporting analytical evidence
- AI-generated operational recommendations
- Interactive Streamlit application
- Microsoft Power BI dashboard
- FastAPI REST API integration
- Human-centered decision support

---

## Dataset

The project uses the Steel Industry Energy Consumption Dataset from the UCI Machine Learning Repository.

[View Original Dataset](https://archive.ics.uci.edu/dataset/851/steel+industry+energy+consumption)

| Dataset Characteristic | Description |
|---|---|
| Industry | Steel manufacturing |
| Reporting period | January–December 2018 |
| Historical measurements | 35,040 |
| Measurement frequency | 15-minute intervals |
| Original features | 11 |
| Processed features | 20 |

The dataset includes energy consumption, reactive power, power factor, CO2 measurements, load classifications, and temporal information.

Python-based preprocessing transforms the original dataset into a structured analytical dataset suitable for SQL queries, machine learning, and business intelligence reporting.

### Data Preparation

- Standardized column names
- Timestamp parsing and validation
- Missing-value inspection
- Duplicate-record inspection
- Chronological sorting
- Temporal feature engineering
- Weekend and weekday classification
- Average interval demand calculation
- PostgreSQL database integration

---

## System Architecture

```mermaid
flowchart TD
    A[Historical Industrial Energy Data]
    B[Python Data Processing]
    C[(PostgreSQL Database)]
    D[Power BI Dashboard]
    E[Deterministic SQL Analytics]
    F[Isolation Forest ML Model]
    G[Analytical Tools]
    H[LangGraph AI Agent]
    I[Local Qwen3 8B LLM]
    J[Streamlit Application]
    K[FastAPI REST API]
    L[Human Review and Decision Support]

    A --> B
    B --> C

    C --> D
    C --> E
    C --> F

    E --> G
    F --> G

    G <--> H
    I <--> H

    H <--> J
    H <--> K

    D --> L
    J --> L
    K --> L
```

The architecture separates data processing, analytical calculations, machine learning, AI reasoning, and application interfaces.

Numerical calculations are performed through predefined analytical tools rather than relying exclusively on language model arithmetic.

---

## 01 — Business Intelligence and Performance Monitoring

### Microsoft Power BI

[![Power BI Dashboard](./screenshots/01_powerbi_dashboard.png)](./screenshots/01_powerbi_dashboard.png)

The Power BI dashboard connects to PostgreSQL and provides visual insights into historical industrial energy performance.

### Dashboard Capabilities

- Total energy consumption
- Average interval energy consumption
- Peak recorded demand
- Total recorded CO2 emissions
- Monthly energy consumption trends
- Hourly consumption patterns
- Energy consumption by load classification
- Interactive weekday and weekend filtering

### Historical Performance Metrics

| Metric | Result |
|---|---:|
| Total energy consumption | 959,636.71 kWh |
| Average interval consumption | 27.39 kWh |
| Peak interval-average demand | 628.72 kW |
| Historical measurements | 35,040 |
| Total recorded CO2 | 403.81 tonnes |

The dashboard provides a foundation for operational reporting and identifying areas that require further investigation.

---

## 02 — Agentic AI and Analytical Tool Orchestration

The AI analyst uses LangGraph to coordinate a locally hosted language model with predefined analytical tools.

Instead of generating unrestricted SQL queries, the agent selects tools designed for specific analytical tasks.

### Agent Workflow

```mermaid
flowchart TD
    A[User Question]
    B[LangGraph Analyst]
    C{Analytical Tool Required?}
    D[Execute Selected Tools]
    E[Return Structured Evidence]
    F[Generate AI Analysis]
    G[Human Review]

    A --> B
    B --> C
    C -->|Yes| D
    D --> E
    E --> B
    C -->|No| F
    F --> G
```

### Available Analytical Tools

| Tool | Purpose |
|---|---|
| `get_energy_summary` | Retrieve overall facility energy performance |
| `get_monthly_trends` | Analyze monthly consumption and demand |
| `get_hourly_patterns` | Identify hourly energy consumption patterns |
| `compare_week_status` | Compare weekday and weekend consumption |
| `analyze_load_types` | Analyze consumption by load classification |
| `detect_anomalies` | Identify unusual consumption using machine learning |
| `analyze_period` | Investigate a selected reporting period |
| `compare_periods` | Compare operational metrics across two periods |
| `investigate_overnight` | Investigate overnight consumption patterns |
| `estimate_energy_cost` | Estimate energy costs using a supplied electricity rate |

The agent can select multiple analytical tools during a single investigation and use their structured results to generate recommendations.

---

## 03 — Machine Learning Anomaly Detection

### Isolation Forest

[![Machine Learning Anomaly Detection](./screenshots/04_anomaly_detection.png)](./screenshots/04_anomaly_detection.png)

The anomaly detection component uses an unsupervised Isolation Forest model to identify unusual historical energy consumption patterns.

Historical consumption baselines are calculated using hour-of-day and weekday/weekend groupings.

The model evaluates energy consumption and deviations from expected historical patterns.

### Demonstrated Results

| Metric | Result |
|---|---:|
| Historical measurements analyzed | 35,040 |
| Configured contamination rate | 1% |
| Flagged anomaly candidates | 350 |
| Flagged high-consumption events | 350 |

### Example Investigation

| Measurement | Result |
|---|---:|
| Recorded energy consumption | 107.82 kWh |
| Historical median baseline | 3.64 kWh |
| Consumption relative to baseline | 29.62x |

The AI analyst interprets machine learning results and recommends potential investigation priorities.

Flagged anomalies are investigation candidates rather than confirmed equipment faults, energy waste, or operational inefficiencies.

---

## 04 — Conversational Operational Analysis

The Streamlit application allows users to investigate operational performance through natural language questions without manually writing SQL queries.

### Period Comparison

[![Period Comparison](./screenshots/05a_period_comparison.png)](./screenshots/05a_period_comparison.png)

The AI agent retrieves structured performance metrics and compares selected reporting periods.

### Demonstrated January–February Comparison

| Metric | January | February | Change |
|---|---:|---:|---:|
| Total energy consumption | 126,238.29 kWh | 91,497.34 kWh | -27.52% |
| Average daily consumption | 4,072.20 kWh | 3,267.76 kWh | -19.75% |
| Peak demand | 612.56 kW | 582.04 kW | -4.98% |
| Recorded CO2 emissions | 53.99 tonnes | 39.24 tonnes | -27.32% |

Average daily consumption provides additional context when comparing months with different numbers of days.

### Conversational Context Retention

[![Conversational Follow-up](./screenshots/05b_conversational_followup.png)](./screenshots/05b_conversational_followup.png)

The application maintains conversation history, allowing users to ask follow-up questions without repeating previous investigation details.

Example:

**Initial question:**

> Compare energy consumption between January and February 2018.

**Follow-up question:**

> Which of those months had higher peak demand, and by what percentage did it decrease?

The agent correctly identifies January as having higher peak demand and reports a 4.98% decrease in February.

### Investigation Reports

Complex investigations can include:

- Executive summary
- Key analytical findings
- Recommended actions
- Data limitations
- Executed analytical tools
- Supporting tool evidence

---

## 05 — Enterprise API Integration

### FastAPI REST API

The analytical agent is also accessible through a REST API, enabling potential integration with external enterprise applications, reporting platforms, and workflow automation systems.

### Available Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service health check |
| POST | `/investigate` | Execute an AI-powered analytical investigation |

### API Request

[![FastAPI Request](./screenshots/06a_fastapi_request.png)](./screenshots/06a_fastapi_request.png)

Example request:

```json
{
  "question": "Compare January and February 2018 energy performance and identify opportunities for improvement."
}
```

### API Response

[![FastAPI Response](./screenshots/06b_fastapi_response.png)](./screenshots/06b_fastapi_response.png)

The demonstrated request successfully returned HTTP 200 with:

- Investigation status
- Original user question
- AI-generated analytical report
- Executed analytical tools
- Structured supporting evidence

Interactive API documentation is provided through Swagger UI.

---

## Security and AI Governance

### Read-Only Database Access

The AI agent connects to PostgreSQL using a dedicated database role with restricted permissions.

The role is configured with:

- Database connection permission
- Schema usage permission
- SELECT access to the analytical table
- Read-only transactions
- SQL statement timeout
- No INSERT, UPDATE, or DELETE permissions on the analytical table

This design limits the agent's ability to modify operational data.

### Controlled Tool Execution

The agent interacts with predefined analytical tools rather than generating and executing unrestricted SQL statements.

Parameterized queries are used for supported date-range investigations.

### Local AI Infrastructure

The language model runs locally through Ollama, reducing reliance on external AI services and paid cloud-based language model APIs.

### Human Oversight

AI-generated findings and recommendations are intended to support professional decision-making.

Operational changes, maintenance decisions, and potential cost-saving opportunities require human verification.

### Credential Management

Database credentials are managed through environment variables and excluded from the public project files.

An `.env.example` file provides configuration guidance without exposing actual credentials.

---

## Engineering Approach

### Hybrid AI and Deterministic Analytics

The platform separates responsibilities across multiple components:

| Component | Responsibility |
|---|---|
| PostgreSQL | Structured data retrieval and aggregation |
| Python | Data processing and deterministic calculations |
| Isolation Forest | Statistical anomaly identification |
| LangGraph | Agent orchestration and tool selection |
| Local LLM | Natural language interpretation and recommendations |
| Power BI | Operational reporting and visualization |
| Human reviewer | Verification and final decision-making |

This architecture reduces dependence on language model arithmetic and makes analytical evidence available for verification.

### Continuous Improvement

The platform supports a data-driven continuous improvement approach:

```mermaid
flowchart LR
    A[Measure Performance]
    B[Identify Unusual Patterns]
    C[Investigate Potential Causes]
    D[Recommend Actions]
    E[Human Validation]
    F[Review Performance]

    A --> B --> C --> D --> E --> F
    F --> A
```

The application supports investigation and recommendation stages. Actual implementation of operational improvements and subsequent performance measurement would require facility-level deployment.

---

## Business Value

The platform demonstrates how artificial intelligence can be integrated with structured enterprise data to support operational decision-making.

Potential applications include:

- Operational performance reporting
- Energy consumption monitoring
- Resource utilization analysis
- Cost estimation
- Unusual consumption investigation
- Management reporting
- Continuous improvement initiatives
- Data-driven decision support

Although demonstrated using steel manufacturing data, the underlying architecture is transferable to other industries, including construction, infrastructure, logistics, and industrial operations.

Potential construction applications include equipment utilization analysis, site energy monitoring, project performance reporting, and resource consumption investigations.

---

## Technology Stack

| Technology | Application |
|---|---|
| Python | Application development and analytical logic |
| Pandas | Data processing and feature engineering |
| NumPy | Numerical processing |
| PostgreSQL | Relational database |
| SQLAlchemy | Database connectivity |
| SQL | Deterministic analytical queries |
| scikit-learn | Machine learning anomaly detection |
| Isolation Forest | Unsupervised anomaly detection |
| LangChain | Language model and tool integration |
| LangGraph | Agentic AI orchestration |
| Ollama | Local AI infrastructure |
| Qwen3 8B | Local language model |
| Power BI | Business intelligence reporting |
| Streamlit | Interactive AI application |
| Plotly | Interactive data visualization |
| FastAPI | REST API development |
| Pydantic | API request validation |
| Uvicorn | Local API hosting |
| Swagger UI | Interactive API documentation |
| Git and GitHub | Version control |

---



## Testing and Evaluation

The platform was evaluated through manual functional testing and analytical result verification.

| Test Scenario | Demonstrated Result |
|---|---|
| Historical data preparation | 35,040 measurements processed |
| PostgreSQL integration | Successful data import and retrieval |
| Restricted database connection | Read-only access verified |
| Analytical tool execution | 10 analytical tools implemented and exercised |
| Machine learning anomaly detection | 350 investigation candidates identified |
| Period comparison | Structured numerical comparison demonstrated |
| Multi-tool orchestration | Multiple analytical tools executed |
| Conversational context | Follow-up investigation demonstrated |
| Streamlit application | Successful interactive execution |
| Power BI integration | Historical dashboard demonstrated |
| REST API integration | Successful HTTP 200 response |

---

## About

Developed as an independent software engineering and applied AI portfolio project exploring the integration of artificial intelligence, machine learning, enterprise databases, business intelligence, and operational analytics.

The project emphasizes agentic AI engineering, deterministic analytical tools, local AI infrastructure, database security, information transparency, and human-centered decision support.

Part of the [AI Construction Management Toolkit](../README.md).
