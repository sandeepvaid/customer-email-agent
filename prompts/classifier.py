from langchain_core.messages import HumanMessage

# ==========================================
# CLASSIFIER PROMPTS
# ==========================================
# You can modify this prompt to match your exact business logic.
# For example, add rules like: "If they mention billing or taxes, urgency is ALWAYS high."

def get_classifier_prompt(email_content: str, sender_email: str) -> HumanMessage:
    return HumanMessage(
        content=(
            f"""
    Analyze this customer email and classify it:

    Email: {email_content}
    From: {sender_email}

    Provide classification including intent, urgency, topic, and summary.
    """
        )
    )
