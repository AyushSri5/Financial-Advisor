import logging
from pathlib import Path
from langchain_chroma import Chroma
from src.config import get_embeddings, CHROMA_DIR

logger = logging.getLogger("financial_advisory.vectorstore")

_vectorstores = {}

def get_vectorstore(collection_name: str) -> Chroma:
    """Get or create a Chroma collection with OpenAI embeddings."""
    if collection_name in _vectorstores:
        return _vectorstores[collection_name]
    
    # Ensure directory exists
    Path(CHROMA_DIR).mkdir(parents=True, exist_ok=True)
    
    try:
        store = Chroma(
            collection_name=collection_name,
            embedding_function=get_embeddings(),
            persist_directory=str(CHROMA_DIR)
        )
        _vectorstores[collection_name] = store
        return store
    except Exception as e:
        logger.error(f"Error initializing Chroma collection {collection_name}: {e}")
        raise
