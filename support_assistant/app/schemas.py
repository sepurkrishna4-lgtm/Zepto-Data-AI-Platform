
"""Pydantic schemas for the Zepto Support Assistant."""

from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    """Input schema for a customer question."""

    query: str = Field(
        ...,
        min_length=1,
        description="Customer question sent to the assistant.",
    )


class SupportResponse(BaseModel):
    """Structured response returned by the assistant."""

    answer: str = Field(
        ...,
        description="Final answer to the customer.",
    )

    sources: list[str] = Field(
        default_factory=list,
        description="Policy document IDs used to create the answer.",
    )

    confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Confidence score between 0 and 1.",
    )
