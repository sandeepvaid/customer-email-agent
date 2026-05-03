from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import RetryPolicy

# Import the State
from core.state import EmailAgentState

# Import Nodes
from nodes.read_email import read_email
from nodes.classify_email import classify_email_node
from nodes.search_documentation import search_documentation
from nodes.draft_email import draft_response
from nodes.human_review import human_review
from nodes.human_instructions import human_instructions
from nodes.send_reply import send_reply

def build_graph():
    """
    Constructs and compiles the StateGraph for the Email Responder Agent.
    """

    # Create the graph
    workflow = StateGraph(EmailAgentState)

    # Add nodes with appropriate error handling
    workflow.add_node("read_email", read_email)
    workflow.add_node("classify_intent", classify_email_node)

    # Add retry policy for nodes that might have transient failures
    workflow.add_node(
        "search_documentation",
        search_documentation,
        retry_policy=RetryPolicy(max_attempts=3)
    )
    workflow.add_node("human_instructions", human_instructions)
    workflow.add_node("draft_response", draft_response)
    workflow.add_node("human_review", human_review)
    workflow.add_node("send_reply", send_reply)

    # Add only the essential edges
    workflow.add_edge(START, "read_email")
    workflow.add_edge("read_email", "classify_intent")
    workflow.add_edge("send_reply", END)

    memory = MemorySaver()
    app = workflow.compile(checkpointer=memory)
    return app
