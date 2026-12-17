from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from app.core.llm import get_llm
from app.schemas.incident import IncidentClassification
from app.agents.prompts import (
    INCIDENT_CLASSIFICATION_PROMPT
)


def classify_incident(
    incident: str
) -> IncidentClassification:

    llm = get_llm()

    structured_llm = llm.with_structured_output(
        IncidentClassification,
        method="function_calling"
    )

    messages = [
        SystemMessage(
            content=INCIDENT_CLASSIFICATION_PROMPT
        ),
        HumanMessage(
            content=incident
        )
    ]

    result = structured_llm.invoke(messages)

    return result