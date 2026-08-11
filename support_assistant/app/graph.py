
"""LangGraph workflow for the Zepto Support Assistant."""

import os
from typing import Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from support_assistant.app.rag import retrieve_documents


class SupportState(TypedDict, total=False):
    """Shared state passed between LangGraph nodes."""

    query: str
    intent: str
    answer: str
    sources: list[str]
    confidence: float


POLICY_KEYWORDS = [
    "delivery",
    "return",
    "refund",
    "membership",
    "tracking",
    "track",
    "cancel",
    "cancellation",
    "damaged",
    "damage",
    "missing",
    "spoiled",
    "gift card",
    "support hours",
    "support",
]


def classify_intent(state: SupportState) -> SupportState:
    """Classify a query as policy-related or general."""

    query = state["query"].lower()

    is_policy_question = any(
        keyword in query
        for keyword in POLICY_KEYWORDS
    )

    intent = (
        "policy_question"
        if is_policy_question
        else "general_question"
    )

    return {
        **state,
        "intent": intent,
    }


def retrieve_and_answer(
    state: SupportState,
) -> SupportState:
    """Retrieve policy context and create a mock answer."""

    retrieved_chunks = retrieve_documents(
        state["query"],
        top_k=3,
    )

    top_result = retrieved_chunks[0]

    sources = [
        result["document_id"]
        for result in retrieved_chunks
    ]

    mock_llm = os.getenv("MOCK_LLM", "1")

    if mock_llm == "1":
        answer = (
            "Based on the retrieved context: "
            f'{top_result["text"]}'
        )
    else:
        answer = (
            "Real LLM mode is optional and is not "
            "used in the graded baseline."
        )

    return {
        **state,
        "answer": answer,
        "sources": sources,
        "confidence": 1.0,
    }


def direct_answer(
    state: SupportState,
) -> SupportState:
    """Return a deterministic response for general questions."""

    return {
        **state,
        "answer": (
            "I can only answer questions about "
            "Zepto policies right now."
        ),
        "sources": [],
        "confidence": 1.0,
    }


def route_after_classification(
    state: SupportState,
) -> Literal[
    "retrieve_and_answer",
    "direct_answer",
]:
    """Route based on the classified intent."""

    if state["intent"] == "policy_question":
        return "retrieve_and_answer"

    return "direct_answer"


def build_graph():
    """Build and compile the LangGraph workflow."""

    graph = StateGraph(SupportState)

    graph.add_node(
        "classify_intent",
        classify_intent,
    )

    graph.add_node(
        "retrieve_and_answer",
        retrieve_and_answer,
    )

    graph.add_node(
        "direct_answer",
        direct_answer,
    )

    graph.add_edge(
        START,
        "classify_intent",
    )

    graph.add_conditional_edges(
        "classify_intent",
        route_after_classification,
        {
            "retrieve_and_answer": "retrieve_and_answer",
            "direct_answer": "direct_answer",
        },
    )

    graph.add_edge(
        "retrieve_and_answer",
        END,
    )

    graph.add_edge(
        "direct_answer",
        END,
    )

    return graph.compile()
