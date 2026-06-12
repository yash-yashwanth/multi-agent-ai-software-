from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_google_genai import ChatGoogleGenerativeAI
from google.colab import userdata

# LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=userdata.get("Gemini_API_Key")
)

# -----------------------------
# State Definition
# -----------------------------
class SoftwareAgencyState(TypedDict):
    user_requirement: str
    project_type: str
    requirement_analysis: str
    architecture_plan: str
    backend_plan: str
    database_plan: str
    qa_plan: str
    review_report: str
    final_report: str


# -----------------------------
# Node 1: Requirement Analyzer
# -----------------------------
def requirement_analyzer(state: SoftwareAgencyState):
    prompt = f"""
    Analyze the following software requirement:

    Requirement: {state['user_requirement']}

    Extract:
    - Project Name
    - Key Features
    - Target Users
    - Complexity Level
    """

    response = llm.invoke(prompt)
    return {"requirement_analysis": response.content}


# -----------------------------
# Node 2: Project Classifier
# -----------------------------
def project_classifier(state: SoftwareAgencyState):
    prompt = f"""
    Classify the project type based on requirement:

    Requirement: {state['user_requirement']}

    Categories:
    - AI Project (keywords: AI, Machine Learning, LLM, RAG)
    - Web Project (keywords: Website, Portfolio, Ecommerce)
    - Enterprise Project (keywords: ERP, Hospital, Bank, University)

    Return only the category.
    """

    response = llm.invoke(prompt)
    return {"project_type": response.content}


# -----------------------------
# Node 3: AI Architect Agent
# -----------------------------
def ai_architect(state: SoftwareAgencyState):
    prompt = f"""
    Design an AI architecture for:

    Requirement: {state['user_requirement']}

    Include:
    - AI modules
    - Model selection
    - Tech stack
    - Integration plan
    """

    response = llm.invoke(prompt)
    return {"architecture_plan": response.content}


# -----------------------------
# Node 4: Frontend Architect Agent
# -----------------------------
def frontend_architect(state: SoftwareAgencyState):
    prompt = f"""
    Design a frontend/web architecture for:

    Requirement: {state['user_requirement']}

    Include:
    - UI/UX modules
    - Frameworks
    - Tech stack
    - Integration plan
    """

    response = llm.invoke(prompt)
    return {"architecture_plan": response.content}


# -----------------------------
# Node 5: Enterprise Architect Agent
# -----------------------------
def enterprise_architect(state: SoftwareAgencyState):
    prompt = f"""
    Design an enterprise architecture for:

    Requirement: {state['user_requirement']}

    Include:
    - Core modules
    - Middleware
    - Tech stack
    - Integration plan
    """

    response = llm.invoke(prompt)
    return {"architecture_plan": response.content}


# -----------------------------
# Node 6: Backend Agent
# -----------------------------
def backend_agent(state: SoftwareAgencyState):
    prompt = f"""
    Create backend design for:

    Requirement: {state['user_requirement']}

    Include:
    - API design
    - Authentication
    - Folder structure
    """

    response = llm.invoke(prompt)
    return {"backend_plan": response.content}


# -----------------------------
# Node 7: Database Agent
# -----------------------------
def database_agent(state: SoftwareAgencyState):
    prompt = f"""
    Create database design for:

    Requirement: {state['user_requirement']}

    Include:
    - Tables
    - Relationships
    - Indexes
    """

    response = llm.invoke(prompt)
    return {"database_plan": response.content}


# -----------------------------
# Node 8: QA Agent
# -----------------------------
def qa_agent(state: SoftwareAgencyState):
    prompt = f"""
    Generate QA plan for:

    Requirement: {state['user_requirement']}

    Include:
    - Test cases
    - Edge cases
    - Automation strategy
    """

    response = llm.invoke(prompt)
    return {"qa_plan": response.content}


# -----------------------------
# Node 9: Reviewer Agent
# -----------------------------
def reviewer_agent(state: SoftwareAgencyState):
    prompt = f"""
    Review all outputs:

    Architecture: {state['architecture_plan']}
    Backend: {state['backend_plan']}
    Database: {state['database_plan']}
    QA: {state['qa_plan']}

    Return:
    - APPROVED
    - NEEDS_REVISION
    """

    response = llm.invoke(prompt)
    return {"review_report": response.content}


# -----------------------------
# Node 10: Final Report
# -----------------------------
def final_report(state: SoftwareAgencyState):
    prompt = f"""
    Create final development report:

    Requirement: {state['user_requirement']}
    Requirement Analysis: {state['requirement_analysis']}
    Project Type: {state['project_type']}
    Architecture: {state['architecture_plan']}
    Backend: {state['backend_plan']}
    Database: {state['database_plan']}
    QA: {state['qa_plan']}
    Review: {state['review_report']}

    Include:
    - Development roadmap
    - Milestones
    - Tech stack summary
    - Risk analysis
    """

    response = llm.invoke(prompt)
    return {"final_report": response.content}


# -----------------------------
# Build Graph
# -----------------------------
builder = StateGraph(SoftwareAgencyState)

builder.add_node("requirement_analyzer", requirement_analyzer)
builder.add_node("project_classifier", project_classifier)
builder.add_node("ai_architect", ai_architect)
builder.add_node("frontend_architect", frontend_architect)
builder.add_node("enterprise_architect", enterprise_architect)
builder.add_node("backend_agent", backend_agent)
builder.add_node("database_agent", database_agent)
builder.add_node("qa_agent", qa_agent)
builder.add_node("reviewer_agent", reviewer_agent)
builder.add_node("final_report", final_report)

builder.add_edge(START, "requirement_analyzer")
builder.add_edge("requirement_analyzer", "project_classifier")

# Conditional Routing
builder.add_conditional_edges(
    "project_classifier",
    lambda state: state["project_type"],
    {
        "AI Project": "ai_architect",
        "Web Project": "frontend_architect",
        "Enterprise Project": "enterprise_architect"
    }
)

builder.add_edge("ai_architect", "backend_agent")
builder.add_edge("frontend_architect", "backend_agent")
builder.add_edge("enterprise_architect", "backend_agent")

builder.add_edge("backend_agent", "database_agent")
builder.add_edge("database_agent", "qa_agent")
builder.add_edge("qa_agent", "reviewer_agent")
builder.add_edge("reviewer_agent", "final_report")
builder.add_edge("final_report", END)

graph = builder.compile()

# -----------------------------
# Run Workflow
# -----------------------------
result = graph.invoke(
    {
        "user_requirement": "Build an AI Interview Assistant"
    }
)

print("========== FINAL DEVELOPMENT REPORT ==========\n")
print(result["final_report"])
