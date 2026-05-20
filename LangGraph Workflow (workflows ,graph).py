from langgraph.graph import StateGraph, END
from typing import TypedDict

from agents.planner_agent import planner_agent
from agents.research_agent import research_agent
from agents.reviewer_agent import reviewer_agent

class GraphState(TypedDict):

    task: str
    plan: str
    research: str
    final_output: str

def planner_node(state):

    return {
        "plan": planner_agent(state["task"])
    }

def research_node(state):

    return {
        "research": research_agent(state["task"])
    }

def reviewer_node(state):

    content = state["plan"] + "\n" + state["research"]

    return {
        "final_output": reviewer_agent(content)
    }

workflow = StateGraph(GraphState)

workflow.add_node(
    "planner",
    planner_node
)

workflow.add_node(
    "research",
    research_node
)

workflow.add_node(
    "reviewer",
    reviewer_node
)

workflow.set_entry_point("planner")

workflow.add_edge(
    "planner",
    "research"
)

workflow.add_edge(
    "research",
    "reviewer"
)

workflow.add_edge(
    "reviewer",
    END
)

app = workflow.compile()