# Email Responder Agent - Project Structure Plan

Based on your requirement to build an agent that reads email content, determines the severity level, and responds using multiple tools and nodes, a graph-based architecture (like LangGraph) is the most robust approach. 

Here is a proposed, modular project structure designed specifically for node-based Agentic AI workflows.

## User Review Required

Since you explicitly requested just the plan without implementation, please review the proposed directory structure below. Let me know if this aligns with the framework you plan to use (e.g., LangGraph, AutoGen) or if you need any adjustments to the architecture.

## Proposed Directory Structure

This structure separates concerns effectively, making it easy to test individual nodes, add new tools, and modify the agent's state graph.

```text
email_responder_agent/
├── main.py                 # Entry point to run the agent (API or CLI)
├── requirements.txt        # Python dependencies (LangGraph, LangChain, etc.)
├── .env.example            # Template for environment variables (API keys, DB credentials)
│
├── core/                   # Core graph definition and configuration
│   ├── __init__.py
│   ├── graph.py            # Defines the StateGraph, adds nodes/edges, and compiles the agent
│   ├── state.py            # Defines the AgentState (e.g., TypedDict containing email content, severity, draft)
│   └── config.py           # Configuration loading (model selection, thresholds)
│
├── nodes/                  # Individual steps/actors in your graph
│   ├── __init__.py
│   ├── fetcher.py          # Node: Connects to email API to fetch incoming emails
│   ├── classifier.py       # Node: LLM call to determine severity (e.g., Low, Medium, High, Critical)
│   ├── context_gatherer.py # Node: Uses tools to fetch relevant info (e.g., CRM data, knowledge base)
│   ├── drafter.py          # Node: Drafts the email response based on severity and gathered context
│   ├── human_review.py     # Node: (Optional) Interrupts flow for high-severity emails to require human approval
│   └── sender.py           # Node: Executes the tool to send the finalized email
│
├── tools/                  # Specific capabilities the agent can invoke
│   ├── __init__.py
│   ├── email_tools.py      # Tools for interacting with Gmail/Outlook APIs (read, send)
│   ├── crm_tools.py        # Tools for querying customer history/status
│   └── kb_tools.py         # Tools for vector search across internal documentation
│
├── prompts/                # Centralized prompt management
│   ├── __init__.py
│   ├── classifier.py       # System prompts for accurate severity classification
│   └── drafter.py          # System prompts detailing the tone and rules for responses
│
└── tests/                  # Robust testing setup
    ├── __init__.py
    ├── test_nodes.py       # Unit tests for individual nodes (mocking LLM calls)
    ├── test_tools.py       # Tests for tool execution
    └── test_graph.py       # Integration tests to ensure state routes correctly based on severity
```

## Component Breakdown

### 1. `core/state.py`
This is the brain's memory. It defines what data moves between nodes. For an email responder, the state might look like:
- `original_email`: String containing the sender, subject, and body.
- `severity`: Enum (Low, Medium, High, Critical).
- `context`: List of strings or documents retrieved by tools.
- `draft_response`: The current iteration of the response.
- `messages`: Standard message history.

### 2. `nodes/`
By separating every major action into a node, you get granular control:
- If an email is classified as **"Critical"** by `classifier.py`, the graph can route it directly to `human_review.py` instead of auto-responding.
- If it is **"Low"** severity (e.g., a simple FAQ), the graph routes it to `context_gatherer.py` and then `drafter.py` for full automation.

### 3. `tools/`
Tools are strictly functional. The `context_gatherer` node might use an LLM equipped with `kb_tools.py` to figure out the answer to a user's question before passing that knowledge to the `drafter` node.

## Next Steps
1. **Review:** Let me know if this structure makes sense for your mental model of the agent.
2. **Framework Confirmation:** Confirm if you are planning to build this using LangGraph or another framework, as that might slightly tweak how we structure the `core/graph.py` file.
3. **Implementation:** Once approved, we can start implementing it node-by-node, starting with the `state.py` and `graph.py` skeleton.
