
# AI Construction Meeting Assistant

An AI-powered workflow automation system designed to transform unstructured construction meeting notes into structured project reports using a locally hosted large language model.

The application integrates automated information extraction, report generation, human-in-the-loop approval, and persistent report storage through n8n.

## Live Application Demonstration

AI-powered meeting documentation, automated report generation,
and human-in-the-loop approval.

![Meeting Assistant Demo](./01-meeting-assistant/meeting_assistant_demo.gif)

## Project Objectives

- Reduce manual meeting documentation.
- Automatically extract action items, deadlines, and responsible personnel.
- Identify project risks, budget concerns, and construction progress.
- Standardize construction meeting reports.
- Maintain human oversight of AI-generated information.
- Support local AI processing and document privacy.

## Key Features

- Web-based meeting notes submission form
- Local AI-powered information extraction
- Structured JSON output parsing
- Automated meeting report generation
- Action item and deadline extraction
- Project risk and budget concern identification
- Construction progress summarization
- Human-in-the-loop approval and rejection
- Reviewer comments and approval tracking
- Persistent meeting report storage
- Automated submission confirmation

## Technology Stack

| Technology | Purpose |
|---|---|
| n8n | Workflow automation and orchestration |
| Docker | Local n8n deployment |
| Ollama | Local language model hosting |
| Qwen 2.5 7B | AI information extraction |
| JavaScript | Data transformation and report generation |
| JSON | Structured AI output |
| n8n Forms | Meeting submission and human review |
| n8n Data Tables | Persistent report storage |

## System Architecture

![Workflow Architecture](screenshots/01_workflow_overview.png)

The workflow consists of the following stages:

1. Users submit unstructured construction meeting notes.
2. The local language model extracts relevant project information.
3. A structured output parser organizes the extracted information into JSON.
4. JavaScript transforms the structured data into a standardized meeting report.
5. A human reviewer evaluates the generated report.
6. Conditional logic routes the report through the approval or rejection branch.
7. The processed report and review information are saved to an n8n Data Table.
8. The user receives a submission confirmation.

## Development and Iterative Improvements

The application was developed through iterative implementation, testing, and workflow refinement.

### 1. AI Information Extraction

The initial workflow focused on transforming unstructured meeting notes into useful project information through local language model integration.

Prompt instructions were refined to extract relevant construction management information, including action items, project risks, financial concerns, and progress updates.

### 2. Structured Output Processing

A structured JSON output parser was incorporated to provide a more consistent format for downstream automation.

This reduced dependence on free-form AI responses and enabled programmatic processing of extracted information.

### 3. Automated Report Generation

JavaScript-based processing was introduced to transform structured AI output into a standardized meeting report.

The report includes:

- Executive summary
- Action items, owners, and deadlines
- Project risks
- Budget concerns
- Construction progress
- Next meeting information

### 4. Human-in-the-Loop Review

Human review was incorporated to address the reliability limitations of AI-generated reports.

Reviewers can approve or reject reports and provide additional comments before the workflow finalizes the review outcome.

Conditional branching separates approved and rejected reports, supporting greater accountability and oversight.

### 5. Persistent Report Storage

An n8n Data Table was integrated to retain processed meeting reports and associated review information.

Stored information includes project details, submission metadata, executive summaries, approval status, reviewer identity, comments, and review timestamps.

### 6. Testing and Failure Analysis

The workflow was tested using realistic synthetic construction meeting notes containing schedule delays, safety concerns, financial changes, and multiple action items.

Testing demonstrated successful extraction of several key project details but also identified incorrect date interpretation, omitted action items, and unsupported completion estimates.

These findings reinforced the importance of human review and additional validation before operational use.

## Application Demonstration

### 1. Meeting Notes Submission

Users submit raw construction meeting notes alongside their name and department.

![Meeting Submission](screenshots/02_meeting_input.png)

### 2. AI Report Generation and Human Review

The application generates a structured meeting report and presents it to a human reviewer.

The reviewer can select an approval decision and provide comments.

![Human Review](screenshots/03_human_review.png)

### 3. Approval Confirmation

The application displays a confirmation after the approved report is processed and saved.

![Approval Confirmation](screenshots/04_approval_confirmation.png)

### 4. Successful Workflow Execution

The completed execution demonstrates local AI processing, structured output parsing, report generation, human review, conditional routing, and persistent storage.

![Successful Execution](screenshots/05_successful_execution.png)

### 5. Persistent Report Storage

Processed reports are stored alongside approval decisions, reviewer information, comments, and timestamps.

![Database Storage](screenshots/06_database_storage.png)

## Testing and Evaluation

The application was tested using fictional meeting notes from the Riverside Commercial Development project.

| Test Scenario | Observed Result |
|---|---|
| Meeting notes submission | Successful |
| Structured JSON extraction | Successful |
| Automated report generation | Successful |
| Action item extraction | Partially successful |
| Schedule delay identification | Successful |
| Budget concern extraction | Successful |
| Construction progress extraction | Successful in selected tests |
| Human approval workflow | Successful |
| Persistent report storage | Successful |
| Date interpretation | Inconsistent |
| Comprehensive safety information extraction | Requires improvement |

Testing was conducted manually rather than through a formal quantitative accuracy benchmark.

The approval branch was demonstrated successfully. The rejection branch is implemented but is not demonstrated in the included screenshots.

## Installation and Setup

### Prerequisites

- Docker Desktop
- n8n
- Ollama
- Sufficient hardware resources for local AI inference

### Download the Language Model

```bash
ollama pull qwen2.5:7b
```

### Configure the Workflow

1. Start the local n8n instance.
2. Ensure Ollama is running.
3. Import the provided workflow.json file into n8n.
4. Configure the Ollama connection.
5. Create or configure the construction_meeting_reports Data Table.
6. Connect the Save Meeting Report node to the appropriate table.
7. Execute the workflow and open the meeting submission form.

### Using the Application

1. Enter your name and department.
2. Submit construction meeting notes.
3. Review the AI-generated meeting report.
4. Select an approval or rejection decision.
5. Provide reviewer comments if necessary.
6. Submit the review and verify the stored report.

## Privacy and Responsible AI

The workflow uses a locally hosted language model to reduce reliance on external AI APIs.

The demonstration uses fictional construction project information rather than confidential company records.

