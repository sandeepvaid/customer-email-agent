from typing import TypedDict, Literal, List, Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

# We use TypedDict to define the exact structure we expect from our LLM when it classifies an email.
class EmailClassification(TypedDict):
    intent: Literal["question", "bug", "billing", "feature", "other"]
    urgency: Literal["low", "medium", "high", "critical"]
    topic: str
    summary: str



# This defines the "memory" of our graph. Every node will read from and write to this state.
class EmailAgentState(TypedDict):
    email_content: str
    sender_email: str
    email_id: str
    # Classification result (populated by the classifier node)
    classification: EmailClassification | None

    # The drafted response (populated by the drafter node)
    draft_response: str | None

    # Instructions from human before drafting (populated by human_instructions node)
    human_instructions: str | None
