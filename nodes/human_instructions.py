from core.state import EmailAgentState
from langgraph.types import Command, interrupt

def human_instructions(state: EmailAgentState) -> Command:
    """Pause to get instructions from human before drafting the email."""

    # We interrupt to get instructions from the human.
    instructions = interrupt({
        "email_id": state.get('email_id', ''),
        "original_email": state.get('email_content', ''),
        "action": "Please provide instructions for the drafted response"
    })

    # The interrupt resumes with the human's instructions.
    return Command(
        update={"human_instructions": instructions.get("instructions", "")},
        goto="draft_response"
    )
