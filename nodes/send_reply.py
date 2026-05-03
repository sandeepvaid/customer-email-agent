from core.state import EmailAgentState


def send_reply(state: EmailAgentState) -> dict:
    """Send the email response"""
    # Integrate with email service
    # TODO: Implement actual email sending
    print(f"Sending reply: {state['draft_response'][:100]}...")
    # Mark email as processed
    return {"processed": True}