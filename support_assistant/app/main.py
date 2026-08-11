
"""FastAPI application for the Zepto Support Assistant."""

from fastapi import FastAPI, HTTPException

from support_assistant.app.graph import build_graph
from support_assistant.app.schemas import (
    AskRequest,
    SupportResponse,
)


app = FastAPI(
    title="Zepto Support Assistant API",
    description=(
        "RAG-based customer support assistant "
        "for Zepto policy questions."
    ),
    version="1.0.0",
)


support_graph = build_graph()


@app.get("/")
def root():
    """Health-check endpoint."""

    return {
        "message": "Zepto Support Assistant API is running."
    }


@app.post(
    "/ask",
    response_model=SupportResponse,
)
def ask_question(
    request: AskRequest,
) -> SupportResponse:
    """Answer a customer question using LangGraph."""

    try:
        result = support_graph.invoke(
            {
                "query": request.query
            }
        )

        response = SupportResponse(
            answer=result["answer"],
            sources=result.get(
                "sources",
                [],
            ),
            confidence=result.get(
                "confidence",
                0.0,
            ),
        )

        return response

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        ) from error
