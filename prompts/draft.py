def draft_prompt(email_content: str, classification: dict, search_results: list, customer_history: dict, human_instructions: str = ""):
    instructions_section = f"\n    - Human Manager Instructions: {human_instructions}" if human_instructions else ""
    return f"""
    You are an expert customer support agent.
    Your goal is to draft a helpful, professional email response.
    
    Context:
    - Email content: {email_content}
    - Classification: {classification}
    - Search results: {search_results}
    - Customer history: {customer_history}{instructions_section}
    
    Draft a response that:
    1. Acknowledges their concern
    2. Provides accurate information
    3. Uses search results when helpful
    4. Maintains a professional tone
    5. Keeps the response concise (max 3 paragraphs)
    {"6. Strictly follows the Human Manager Instructions provided above." if human_instructions else ""}
    
    Draft:
    """