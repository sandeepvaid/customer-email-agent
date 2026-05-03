from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage
from core.state import EmailAgentState, EmailClassification
from prompts.classifier import get_classifier_prompt
from langgraph.types import  Command


from core.llm import llm

# 2. Bind the LLM to output a specific structure. 
# LangChain's `with_structured_output` will force Gemini to return JSON that perfectly matches our `EmailClassification` TypedDict.
structured_llm = llm.with_structured_output(EmailClassification)

def classify_email_node(state: EmailAgentState):
    """
    This node reads the email content from the state and classifies its intent and urgency.
    """
    print("--- NODE: CLASSIFYING EMAIL ---",state["email_content"], state["sender_email"])
    system_prompt = get_classifier_prompt(state["email_content"], state["sender_email"])
    print(system_prompt)
    classification_result = structured_llm.invoke([system_prompt])

    print(f"Classification Result: Intent='{classification_result['intent']}', Urgency='{classification_result['urgency']}'")
    
    # In LangGraph, nodes return a dictionary containing the specific state keys they want to update.
    # Here, we update the `classification` key in our `EmailAgentState`.

    # Determine next node based on classification
    if classification_result['intent'] == 'billing' or classification_result['urgency'] == 'critical':
        goto = "human_instructions"
    elif classification_result['intent'] in ['question', 'feature']:
        goto = "search_documentation"
    else:
        goto = "draft_response"

    # Store classification as a single dict in state
    return Command(
        update={"classification": classification_result},
        goto=goto
    )
