import os

import pytest

from app.utils.llm_vendor import set_api_key_for_vendor


@pytest.mark.parametrize(
    ("vendor", "expected_env_var"),
    [
        ("openai", "OPENAI_API_KEY"),
        ("anthropic", "ANTHROPIC_API_KEY"),
        ("google", "GOOGLE_API_KEY"),
        ("groq", "GROQ_API_KEY"),
        ("mistral", "MISTRAL_API_KEY"),
        ("cohere", "CO_API_KEY"),
        ("bedrock", "AWS_BEARER_TOKEN_BEDROCK"),
        ("huggingface", "HF_TOKEN"),
        ("deepseek", "DEEPSEEK_API_KEY"),
        ("grok", "XAI_API_KEY"),
        ("xai", "XAI_API_KEY"),
        ("ollama", "OLLAMA_API_KEY"),
        ("openrouter", "OPENROUTER_API_KEY"),
        ("vercel", "VERCEL_AI_GATEWAY_API_KEY"),
        ("perplexity", "PERPLEXITY_API_KEY"),
        ("fireworks", "FIREWORKS_API_KEY"),
        ("together", "TOGETHER_API_KEY"),
        ("azure", "AZURE_OPENAI_API_KEY"),
        ("heroku", "HEROKU_INFERENCE_KEY"),
        ("github", "GITHUB_API_KEY"),
        ("cerebras", "CEREBRAS_API_KEY"),
        ("litellm", "OPENAI_API_KEY"),
        ("unknown-vendor", "API_KEY"),
    ],
)
def test_set_api_key_for_vendor_maps_expected_env_var(
    monkeypatch: pytest.MonkeyPatch,
    vendor: str,
    expected_env_var: str,
) -> None:
    monkeypatch.delenv(expected_env_var, raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    set_api_key_for_vendor(vendor, "test-secret-key")

    assert os.environ.get(expected_env_var) == "test-secret-key"
    if expected_env_var != "OPENAI_API_KEY":
        assert "OPENAI_API_KEY" not in os.environ


def test_set_api_key_for_vendor_none_leaves_env_unchanged(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("DEEPSEEK_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    set_api_key_for_vendor("deepseek", None)

    assert "DEEPSEEK_API_KEY" not in os.environ
    assert "OPENAI_API_KEY" not in os.environ
