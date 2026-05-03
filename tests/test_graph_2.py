import sys
import os

from dotenv import load_dotenv
from langgraph.types import Command

# Ensure we load environment variables for testing
load_dotenv()

from core.graph import build_graph

def test_classifier_flow():
    """
    Tests the graph execution by passing a mock email as a HumanMessage
    and validating that the classifier node correctly processes it.
    """
    print("Initializing test graph...")
    app = build_graph()
    
    # 1. Setup our test data (a mocked email)
    test_email_content = """
    Hi Support,
    The food I ordered is late and I want my money to be refunded because I am not able to eat that food.
    - John
    """


    print("\n[Test] Sending email to agent...")
    
    # 2. Prepare the initial state
    initial_state = {
        "email_content": test_email_content,
        "sender_email": "vaid@gmail.com",
        "email_id": "test-001",
        "messages": []
    }
    config = {"configurable": {"thread_id": "customer_123"}}
    
    
    # 3. Invoke the graph (it will pause at the interrupt)
    print("\n[System] Graph is running...")
    # Because of the checkpointer, it returns the state exactly as it was when it paused
    app.invoke(initial_state, config)
    
    # We loop to handle potentially multiple interrupts
    while True:
        current_state = app.get_state(config)
        
        # If there are no interrupts, the graph has finished
        if not current_state.tasks or not current_state.tasks[0].interrupts:
            break
            
        interrupt_data = current_state.tasks[0].interrupts[0].value
        action = interrupt_data.get('action')
        
        if action == "Please provide instructions for the drafted response":
            print("\n===============================")
            print("🛑 HUMAN INSTRUCTIONS REQUIRED 🛑")
            print("===============================\n")
            print(f"Original Email: {interrupt_data.get('original_email')}")
            instructions = input("\nPlease type the core points/instructions for the reply: ")
            print("\n[System] Resuming Graph with human instructions...")
            app.invoke(Command(resume={"instructions": instructions}), config)
            
        elif action == "Please review and approve/edit this response":
            print("\n===============================")
            print("🛑 HUMAN REVIEW REQUIRED 🛑")
            print("===============================\n")
            print(f"Original Email: {interrupt_data.get('original_email')}")
            urgency = interrupt_data.get('urgency')
            print(f"Urgency: {urgency.upper() if urgency else 'UNKNOWN'}")
            print("-" * 30)
            print("AI DRAFTED RESPONSE:")
            print(interrupt_data.get('draft_response'))
            print("-" * 30)
            
            # Ask the human via the terminal!
            user_input = input("\nDoes this look good? (y/n): ")
            
            if user_input.lower() == 'y':
                feedback = {"approved": True, "edited_response": interrupt_data.get('draft_response')}
            else:
                new_text = input("Please type your new/edited response: ")
                feedback = {"approved": True, "edited_response": new_text}
                
            print("\n[System] Resuming Graph with human feedback...")
            app.invoke(Command(resume=feedback), config)

    final_state = app.get_state(config).values
    print("\n--- FINAL STATE OUTPUT ---")
    print(f"Sent Message: {final_state.get('draft_response')}")

if __name__ == "__main__":
    test_classifier_flow()
