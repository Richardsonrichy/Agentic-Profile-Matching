# AI Recruitment Agent Architecture

## Project Overview

The AI Recruitment Agent is an intelligent resume matching system built using:

- LangGraph
- RAG (Retrieval-Augmented Generation)
- ChromaDB Vector Database
- HuggingFace Embeddings
- Streamlit Dashboard

The system performs:

- Semantic resume search
- Intelligent candidate ranking
- Multi-round screening
- Explainable AI recommendations
- Recruiter feedback-based reranking
- Interview question generation
- PDF report export

---

# High-Level Architecture

```mermaid
flowchart TD

    A[Recruiter Query Input]

    --> B[Requirement Extraction]

    --> C[Recruiter Feedback Processing]

    --> D[Semantic Resume Search - RAG]

    --> E[ChromaDB Vector Retrieval]

    --> F[Candidate Ranking Engine]

    --> G[Candidate Comparison]

    --> H[Multi-Round Screening]

    --> I[Interview Question Generation]

    --> J[Explainability Engine]

    --> K[PDF Report Generator]

    --> L[Streamlit Dashboard]

    --> M[Final Recruiter Output]
```

---

# LangGraph Workflow

```mermaid
stateDiagram-v2

    [*] --> ExtractRequirements

    ExtractRequirements --> ProcessFeedback

    ProcessFeedback --> SearchResumes

    SearchResumes --> RankCandidates

    RankCandidates --> CompareCandidates

    CompareCandidates --> ScreeningEngine

    ScreeningEngine --> InterviewQuestions

    InterviewQuestions --> GeneratePDF

    GeneratePDF --> EndWorkflow

    EndWorkflow --> [*]
```

---

# Core Components

## 1. Resume Loader

Responsible for:

- Loading resumes from local storage
- Supporting:
  - PDF
  - DOCX
  - TXT
- Extracting raw text content

File:
`src/loaders/resume_loader.py`

---

## 2. RAG Engine

Responsible for:

- Resume chunking
- Embedding generation
- Semantic similarity search
- Vector database storage

Technologies:

- HuggingFace Embeddings
- ChromaDB
- RecursiveCharacterTextSplitter

File:
`src/rag/rag_engine.py`

---

## 3. Requirement Extraction Tool

Extracts:

- Skills
- Experience
- Priority requirements

Example:

Input:
`React developer with 5 years experience`

Extracted:

```json
{
  "skills": ["React"],
  "experience": 5
}
```

File:
`src/tools/requirement_extractor.py`

---

## 4. Candidate Ranking Engine

Responsible for:

- Weighted skill scoring
- Priority skill handling
- Experience-based ranking
- Match percentage calculation
- Recommendation generation

Features:

- Dynamic weighting
- Priority skill boosting
- Missing skill penalties
- Recruiter feedback reranking

File:
`src/ranking/candidate_ranker.py`

---

## 5. Screening Engine

Performs:

- Multi-round candidate evaluation
- Strength analysis
- Gap analysis
- Final recommendation generation

Output:

- Strong Match
- Moderate Match
- Weak Match

File:
`src/tools/screening_engine.py`

---

## 6. Interview Question Generator

Generates candidate-specific:

- Technical questions
- Behavioral questions
- Domain-specific screening questions

File:
`src/tools/interview_question_generator.py`

---

## 7. Candidate Comparison Engine

Provides:

- Side-by-side comparison
- Match score comparison
- Skill gap comparison
- Experience comparison

File:
`src/tools/candidate_comparer.py`

---

## 8. Streamlit Dashboard

Provides recruiter-facing UI.

Features:

- Hiring query input
- Recruiter feedback loop
- Candidate tabs
- Resume preview
- Screening analysis
- Interview questions
- KPI dashboard
- PDF report export

File:
`streamlit_app.py`

---

# Multi-Round Screening Workflow

## Round 1 — Initial Screening

Goal:
- Retrieve top matching candidates using semantic search

Process:
- RAG similarity search
- Initial ranking

---

## Round 2 — Deep Analysis

Goal:
- Analyze:
  - experience
  - skill gaps
  - recruiter priorities

Process:
- Weighted scoring
- Explainability analysis

---

## Round 3 — Final Recommendation

Goal:
- Generate final recruiter recommendation

Output:
- Strong Hire
- Moderate Hire
- Reject

---

# Explainable AI Features

The system provides:

- Match percentage
- Missing skills
- Strength analysis
- Gap analysis
- Recruiter feedback reasoning
- Ranking adjustment explanations

Example:

`Ranking updated because recruiter prioritized AWS`

---

# Recruiter Feedback Loop

Recruiters can dynamically refine searches.

Examples:

- Prioritize AWS
- Strict experience filtering
- Prefer Kubernetes

The system automatically:

- Updates requirements
- Reranks candidates
- Explains ranking changes

---

# Vector Database Architecture

## Embedding Model

`sentence-transformers/all-MiniLM-L6-v2`

---

## Chunking Strategy

- Chunk Size: 500
- Chunk Overlap: 100

---

## Vector Store

`ChromaDB`

---

# Supported Resume Formats

The system supports:

- PDF
- DOCX
- TXT

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core backend |
| LangGraph | Agent workflow |
| LangChain | RAG pipeline |
| ChromaDB | Vector database |
| HuggingFace | Embeddings |
| Streamlit | Frontend dashboard |
| Faker | Synthetic resume generation |
| ReportLab | PDF export |

---

# Final Workflow Summary

1. Recruiter enters hiring query
2. Requirements extracted
3. Recruiter feedback processed
4. Semantic resume retrieval performed
5. Candidates ranked intelligently
6. Multi-round screening executed
7. Interview questions generated
8. Explainability analysis generated
9. PDF recruiter report exported
10. Results displayed in dashboard

---

# Project Outcome

The AI Recruitment Agent successfully demonstrates:

- Agentic AI workflow orchestration
- Semantic resume retrieval
- Explainable AI ranking
- Recruiter feedback adaptation
- Multi-stage candidate screening
- Production-style recruiter dashboard