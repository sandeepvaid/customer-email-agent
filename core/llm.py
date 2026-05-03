from langchain.chat_models import init_chat_model

# Initialize the common Google Gemini LLM
# This instance can be imported and used by any node in the graph.
llm = init_chat_model(
    "gemini-2.5-flash",
    model_provider="google_genai",
    temperature=0
)
