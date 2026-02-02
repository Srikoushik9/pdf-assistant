import os
from langchain_openai import ChatOpenAI


def get_llm(temperature=0.7):
    """
    Get configured LLM instance
    
    Args:
        temperature: Controls randomness in responses (0.0 to 1.0)
                    0.0 = deterministic, 1.0 = more creative
    
    Returns:
        ChatOpenAI instance configured for OpenRouter
    """
    return ChatOpenAI(
        model="openai/gpt-4o-mini",
        api_key=os.getenv("OPENROUTER_API_KEY"),
        temperature=temperature,
        base_url="https://openrouter.ai/api/v1",
    )
