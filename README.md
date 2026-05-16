# 🤖 AI Recruitment Agent

An intelligent semantic resume matching platform built using:

- LangGraph
- Retrieval-Augmented Generation (RAG)
- ChromaDB
- HuggingFace Embeddings
- Streamlit

The system performs:

- Semantic candidate search
- Intelligent resume ranking
- Multi-round candidate screening
- Explainable AI recommendations
- Recruiter feedback reranking
- Interview question generation
- PDF recruiter report export

---

# 🚀 Features

## ✅ Semantic Resume Matching

Uses vector embeddings and ChromaDB to perform semantic resume retrieval instead of keyword matching.

---

## ✅ LangGraph Workflow

Implements agentic workflow orchestration using LangGraph.

Workflow:

```text
START
↓
Extract Requirements
↓
Recruiter Feedback Processing
↓
Semantic Resume Search
↓
Candidate Ranking
↓
Candidate Comparison
↓
Multi-Round Screening
↓
Interview Question Generation
↓
PDF Report Export
↓
END
```

---

## ✅ Multi-Round Screening

The system performs:

### Round 1
Initial semantic resume filtering

### Round 2
Deep candidate analysis

### Round 3
Final recommendation generation

---

## ✅ Explainable AI

The platform explains:

- Why candidates ranked higher
- Skill gaps
- Missing technologies
- Experience analysis
- Recruiter feedback adjustments

---

## ✅ Recruiter Feedback Loop

Recruiters can dynamically refine searches.

Examples:

```text
Prioritize AWS
Strict experience filtering
Prefer Kubernetes
```

The system automatically reranks candidates.

---

## ✅ Interview Question Generation

Generates:

- Technical questions
- Behavioral questions
- Skill-specific screening questions

---

## ✅ PDF Report Export

Exports recruiter-ready PDF reports.

---

# 🏗️ Project Architecture

```text
src/
│
├── agents/
├── loaders/
├── rag/
├── ranking/
├── tools/
├── utils/
├── ui/
│
tests/
│
data/
│
vector_store/
```

---

# 🧠 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend |
| LangGraph | Agent orchestration |
| LangChain | RAG pipeline |
| ChromaDB | Vector database |
| HuggingFace | Embeddings |
| Streamlit | Frontend dashboard |
| Faker | Synthetic resume generation |
| ReportLab | PDF export |

---

# 📂 Supported Resume Formats

The platform supports:

- PDF
- DOCX
- TXT

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone <repo-url>
cd Agentic-Profile-Matching
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## 4. Install Requirements

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Application

## Streamlit Dashboard

```bash
streamlit run streamlit_app.py
```

OR

```bash
streamlit run src/ui/streamlit_app.py
```

depending on project structure.

---

# 🧪 Run Tests

## Requirement Extraction Test

```bash
py -m tests.test_requirement_extractor
```

Expected Output:

```text
Requirement extraction test passed!
```

---

# 📊 Example Queries

## Frontend Hiring

```text
React developer with 5 years experience
```

Feedback:

```text
Prioritize AWS
```

---

## DevOps Hiring

```text
DevOps engineer with Kubernetes
```

Feedback:

```text
Strict experience filtering
```

---

## AI Engineer Hiring

```text
AI engineer with LangChain
```

Feedback:

```text
Prefer AWS
```

---

# 📸 Dashboard Features

The Streamlit dashboard provides:

- Hiring query input
- Recruiter feedback loop
- Candidate ranking
- Resume preview
- Screening analysis
- Interview questions
- KPI dashboard
- PDF export

---

# 📁 Documentation

| File | Purpose |
|---|---|
| architecture.md | System architecture |
| test_scenarios.md | Recruiter conversation flows |
| tests/test_cases.md | Validation scenarios |

---

# 🧪 Testing Scenarios

The project includes:

- React hiring
- DevOps screening
- AI engineer hiring
- Java backend recruitment
- Cloud engineer evaluation
- Full stack screening

---

# 📈 Explainability Features

The platform provides:

- Match percentage
- Skill analysis
- Missing skills
- Experience scoring
- Recruiter feedback reasoning
- Final recommendation explanation

---

# 📌 Final Outcome

The AI Recruitment Agent demonstrates:

- Agentic AI orchestration
- Semantic retrieval systems
- Explainable candidate ranking
- Multi-round AI screening
- Production-grade recruiter workflows
- Intelligent hiring automation