import os


def set_api_key_for_vendor(vendor: str, api_key: str | None) -> None:
    """Set the appropriate API key environment variable for the vendor.

    Args:
        vendor: The AI provider vendor (e.g., 'openai', 'anthropic', 'google')
        api_key: The API key to set; when None, the environment is left unchanged
    """
    if api_key is None:
        return

    # Map vendors to their environment variable names expected by pydantic-ai
    env_var_map = {
        "openai": "OPENAI_API_KEY",
        "anthropic": "ANTHROPIC_API_KEY",
        "google": "GOOGLE_API_KEY",
        "groq": "GROQ_API_KEY",
        "mistral": "MISTRAL_API_KEY",
        "cohere": "CO_API_KEY",
        "bedrock": "AWS_BEARER_TOKEN_BEDROCK",
        "huggingface": "HF_TOKEN",
        # OpenAI-compatible and additional providers
        "deepseek": "DEEPSEEK_API_KEY",
        "grok": "XAI_API_KEY",
        "xai": "XAI_API_KEY",
        "ollama": "OLLAMA_API_KEY",
        "openrouter": "OPENROUTER_API_KEY",
        "vercel": "VERCEL_AI_GATEWAY_API_KEY",
        "perplexity": "PERPLEXITY_API_KEY",
        "fireworks": "FIREWORKS_API_KEY",
        "together": "TOGETHER_API_KEY",
        "azure": "AZURE_OPENAI_API_KEY",
        "heroku": "HEROKU_INFERENCE_KEY",
        "github": "GITHUB_API_KEY",
        "cerebras": "CEREBRAS_API_KEY",
        "litellm": "OPENAI_API_KEY",
    }

    env_var = env_var_map.get(vendor, "API_KEY")
    os.environ[env_var] = api_key
