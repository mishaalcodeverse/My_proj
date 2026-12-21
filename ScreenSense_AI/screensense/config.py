from dataclasses import dataclass
import os

@dataclass
class Settings:
    provider: str = "ollama"
    model: str = "qwen2.5vl:7b"
    ollama_url: str = "http://localhost:11434"
    api_key: str = ""
    api_base: str = ""

    @classmethod
    def from_env(cls):
        return cls(
            provider=os.getenv("SCREENSENSE_PROVIDER", "ollama"),
            model=os.getenv("SCREENSENSE_MODEL", "qwen2.5vl:7b"),
            ollama_url=os.getenv("OLLAMA_URL", "http://localhost:11434"),
            api_key=os.getenv("OPENAI_API_KEY", ""),
            api_base=os.getenv("OPENAI_BASE_URL", "")
        )
