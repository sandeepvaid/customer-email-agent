from core.graph import build_graph

def run_agent():
    """
    Main entry point for running the agent in a production-like setting.
    (For testing, use the files in the tests/ directory).
    """
    app = build_graph()
    
    print("Email Responder Agent is ready. (Add CLI or API hook here later)")
    
if __name__ == "__main__":
    run_agent()

