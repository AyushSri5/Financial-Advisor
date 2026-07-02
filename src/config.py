"""
Global configuration for the Financial Advisory System.
Loads environment variables and initializes shared resources (LLM, embeddings).
"""

import os
import logging
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

# ---------------------------------------------------------------------------
# Environment
# ---------------------------------------------------------------------------
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o")
CHROMA_PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "./chroma_db")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL.upper(), logging.INFO),
    format="%(asctime)s | %(name)-28s | %(levelname)-7s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("financial_advisory")

# ---------------------------------------------------------------------------
# LLM & Embeddings  (lazy singletons)
# ---------------------------------------------------------------------------
_llm: ChatOpenAI | None = None
_embeddings: OpenAIEmbeddings | None = None


def get_llm(temperature: float = 0.1) -> ChatOpenAI:
    """Return a shared ChatOpenAI instance (created on first call)."""
    global _llm
    if _llm is None:
        _llm = ChatOpenAI(
            model=LLM_MODEL,
            temperature=temperature,
            api_key=OPENAI_API_KEY,
            streaming=True,
        )
        logger.info("Initialized LLM: %s (temp=%.1f)", LLM_MODEL, temperature)
    return _llm


def get_embeddings() -> OpenAIEmbeddings:
    """Return a shared OpenAIEmbeddings instance."""
    global _embeddings
    if _embeddings is None:
        _embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            api_key=OPENAI_API_KEY,
        )
        logger.info("Initialized embeddings: text-embedding-3-small")
    return _embeddings


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHROMA_DIR = PROJECT_ROOT / CHROMA_PERSIST_DIR
