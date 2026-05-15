from langgraph.graph import StateGraph, END

from app.graph.state import GraphState

from app.graph.nodes.analyze_query import (
    analyze_query
)

from app.graph.nodes.retrieve_context import (
    retrieve_context
)

from app.graph.nodes.confidence_check import (
    confidence_check
)

from app.graph.nodes.generate_answer import (
    generate_answer
)

from app.graph.nodes.clarification import (
    ask_clarification
)

from app.graph.nodes.structure_response import (
    structure_response
)


workflow = StateGraph(GraphState)

workflow.add_node(
    "analyze_query",
    analyze_query
)

workflow.add_node(
    "retrieve_context",
    retrieve_context
)

workflow.add_node(
    "confidence_check",
    confidence_check
)

workflow.add_node(
    "generate_answer",
    generate_answer
)

workflow.add_node(
    "ask_clarification",
    ask_clarification
)

workflow.add_node(
    "structure_response",
    structure_response
)

workflow.set_entry_point(
    "analyze_query"
)

workflow.add_edge(
    "analyze_query",
    "retrieve_context"
)

workflow.add_edge(
    "retrieve_context",
    "confidence_check"
)


def route_decision(state: GraphState):

    if state["needs_clarification"]:

        return "ask_clarification"

    return "generate_answer"


workflow.add_conditional_edges(
    "confidence_check",
    route_decision
)

workflow.add_edge(
    "generate_answer",
    "structure_response"
)

workflow.add_edge(
    "ask_clarification",
    "structure_response"
)

workflow.add_edge(
    "structure_response",
    END
)

graph = workflow.compile()