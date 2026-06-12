# 🚀 AI Software Agency using LangGraph

A Multi-Agent AI Software Development Workflow built with **LangGraph**, **LangChain**, and **Google Gemini**.

This project simulates a software agency where specialized AI agents collaborate to analyze requirements, design architectures, create backend and database plans, generate QA strategies, review outputs, and produce a final development roadmap.

---

## 📌 Overview

The system automates the early stages of software development by orchestrating multiple AI agents through a LangGraph workflow.

Given a software requirement, the workflow:

1. Analyzes the requirement
2. Classifies the project type
3. Routes to the appropriate architect
4. Creates backend and database plans
5. Generates a QA strategy
6. Reviews all outputs
7. Produces a final development report

---

## ✨ Features

### Requirement Analyzer Agent

* Extracts project details
* Identifies target users
* Estimates complexity

### Project Classifier Agent

Classifies projects into:

* 🤖 AI Project
* 🌐 Web Project
* 🏢 Enterprise Project

### Architecture Agents

#### AI Architect

Generates:

* AI modules
* Model selection
* AI integration strategy

#### Frontend Architect

Generates:

* UI/UX architecture
* Frontend stack
* Integration plan

#### Enterprise Architect

Generates:

* Enterprise modules
* Middleware architecture
* Business workflows

### Backend Agent

Creates:

* API architecture
* Authentication strategy
* Folder structure

### Database Agent

Creates:

* Database schema
* Relationships
* Indexing strategy

### QA Agent

Generates:

* Test cases
* Edge cases
* Automation strategy

### Reviewer Agent

Reviews all outputs and returns:

* APPROVED
* NEEDS_REVISION

### Final Report Agent

Produces:

* Development roadmap
* Milestones
* Tech stack summary
* Risk analysis

---

## 🏗 Workflow Architecture

```text
START
  │
  ▼
Requirement Analyzer
  │
  ▼
Project Classifier
  │
  ├── AI Project ─────────► AI Architect
  │
  ├── Web Project ────────► Frontend Architect
  │
  └── Enterprise Project ─► Enterprise Architect
                                │
                                ▼
                         Backend Agent
                                │
                                ▼
                         Database Agent
                                │
                                ▼
                            QA Agent
                                │
                                ▼
                        Reviewer Agent
                                │
                                ▼
                         Final Report
                                │
                                ▼
                               END
```

---

## 🛠 Tech Stack

| Technology       | Purpose                 |
| ---------------- | ----------------------- |
| Python           | Programming Language    |
| LangGraph        | Workflow Orchestration  |
| LangChain        | LLM Integration         |
| Gemini 2.5 Flash | AI Reasoning            |
| Google Colab     | Development Environment |

---

## 📂 Project Structure

```text
AI-Software-Agency/
│
├── software_agency.py
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/ai-software-agency.git

cd ai-software-agency
```

### Install Dependencies

```bash
pip install langgraph
pip install langchain
pip install langchain-google-genai
```

---

## 🔑 Configure Gemini API Key

### Google Colab

```python
from google.colab import userdata

api_key = userdata.get("Gemini_API_Key")
```

---

## 🚀 Usage

```python
result = graph.invoke(
    {
        "user_requirement":
        "Build an AI Interview Assistant"
    }
)

print(result["final_report"])
```

---

## 📋 Example Input

```text
Build an AI Interview Assistant
```

### Example Workflow

```text
Requirement Analysis
        ↓
Project Classification
        ↓
AI Architect
        ↓
Backend Design
        ↓
Database Design
        ↓
QA Strategy
        ↓
Review
        ↓
Final Development Report
```

---

## 📊 Example Output

The system automatically generates:

* Requirement Analysis
* Project Classification
* Architecture Design
* Backend Plan
* Database Schema
* QA Strategy
* Technical Review
* Development Roadmap

---

## 🎯 Use Cases

* Software Consultancy Automation
* Startup MVP Planning
* AI Product Design
* Enterprise Solution Architecture
* Technical Documentation
* Solution Engineering

---

## 🔮 Future Enhancements

* Human-in-the-Loop Approval
* Multi-LLM Support
* Memory-Enabled Agents
* RAG Integration
* Autonomous Code Generation
* Deployment Planning Agent
* Cost Estimation Agent
* Project Management Agent

---

## 🤝 Contributing

Contributions are welcome.

```bash
Fork → Clone → Develop → Commit → Pull Request
```

---

## 📜 License

MIT License

---

## ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

🚀 Build your own AI Software Agency

---

Built with ❤️ using LangGraph, LangChain, and Google Gemini.
