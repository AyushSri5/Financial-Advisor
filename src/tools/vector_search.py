import json
import logging
from langchain.tools import tool
from src.storage.vectorstore import get_vectorstore

logger = logging.getLogger("financial_advisory.tools.vector_search")

@tool
def search_financial_knowledge(query: str) -> str:
    """
    Semantic search over the financial knowledge base collection.
    Use this to find definitions of financial terms, concepts, theories, and strategies.
    
    Args:
        query: The search string (e.g., 'What is Modern Portfolio Theory?')
        
    Returns:
        String containing the top relevant documents and their relevance scores.
    """
    try:
        store = get_vectorstore("financial_knowledge")
        results = store.similarity_search_with_score(query, k=3)
        if not results:
            return "No relevant financial knowledge found for this query."
        
        formatted = []
        for doc, score in results:
            formatted.append(f"Score: {score:.4f} | Content: {doc.page_content}")
            
        return "\n\n".join(formatted)
    except Exception as e:
        logger.error(f"Search failed: {e}")
        return f"Error searching financial knowledge: {e}"

@tool
def store_analysis(content: str, analysis_type: str) -> str:
    """
    Store an analysis result in ChromaDB with metadata for future reference.
    
    Args:
        content: The text content of the analysis to store
        analysis_type: The category of analysis ('market', 'portfolio', or 'risk')
        
    Returns:
        Status message string.
    """
    try:
        valid_types = ['market', 'portfolio', 'risk']
        if analysis_type not in valid_types:
            return f"Error: analysis_type must be one of {valid_types}"
            
        collection_name = f"{analysis_type}_analyses"
        store = get_vectorstore(collection_name)
        
        store.add_texts(
            texts=[content],
            metadatas=[{"type": analysis_type}]
        )
        return f"Analysis successfully stored in {collection_name} collection."
    except Exception as e:
        logger.error(f"Failed to store analysis: {e}")
        return f"Error storing analysis: {e}"
