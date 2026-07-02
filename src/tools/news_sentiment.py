import json
import random
from datetime import datetime, timedelta
import logging
from langchain.tools import tool

logger = logging.getLogger("financial_advisory.tools.news_sentiment")

@tool
def get_market_news(topic: str) -> str:
    """
    Return realistic simulated financial news headlines with dates and sources for a given topic.
    
    Args:
        topic: The topic to search for (e.g., 'technology', 'AAPL', 'Federal Reserve')
        
    Returns:
        JSON string containing a list of news headlines.
    """
    sources = ["Bloomberg", "Reuters", "CNBC", "Wall Street Journal", "Financial Times", "Yahoo Finance"]
    
    # Generic templates for simulated news
    templates = [
        "{topic} stocks rally following positive economic data",
        "Analysts raise price targets for {topic} amidst strong demand",
        "{topic} sector faces headwinds from regulatory pressures",
        "Investors pour money into {topic} ETFs looking for yield",
        "{topic} earnings surprise to the upside, driving market momentum",
        "Concerns grow over {topic} valuation multiples",
        "Federal Reserve comments impact {topic} outlook",
        "New innovations in {topic} spark investor interest"
    ]
    
    news = []
    now = datetime.now()
    
    # Generate 5-8 headlines
    num_headlines = random.randint(5, 8)
    
    for i in range(num_headlines):
        template = random.choice(templates)
        source = random.choice(sources)
        days_ago = random.randint(0, 7)
        date = (now - timedelta(days=days_ago)).strftime("%Y-%m-%d")
        
        headline = template.format(topic=topic.upper() if len(topic) <= 4 else topic.title())
        
        news.append({
            "date": date,
            "source": source,
            "headline": headline
        })
        
    # Sort by date descending
    news.sort(key=lambda x: x["date"], reverse=True)
    
    return json.dumps({"topic": topic, "news": news}, indent=2)

@tool
def analyze_sentiment(text: str) -> str:
    """
    Analyze sentiment of financial text using simple keyword heuristics.
    
    Args:
        text: The financial text to analyze
        
    Returns:
        JSON string containing sentiment score, label, and key phrases.
    """
    bullish_keywords = ['rally', 'positive', 'strong', 'growth', 'surge', 'up', 'high', 'beat', 'upgrade', 'buy', 'bull']
    bearish_keywords = ['drop', 'fall', 'negative', 'weak', 'decline', 'down', 'low', 'miss', 'downgrade', 'sell', 'bear', 'risk', 'headwind']
    
    text_lower = text.lower()
    
    bull_count = sum(text_lower.count(word) for word in bullish_keywords)
    bear_count = sum(text_lower.count(word) for word in bearish_keywords)
    
    total = bull_count + bear_count
    
    if total == 0:
        score = 0.0
    else:
        # Score from -1 to 1
        score = (bull_count - bear_count) / total
        
    if score > 0.2:
        label = "Bullish"
    elif score < -0.2:
        label = "Bearish"
    else:
        label = "Neutral"
        
    return json.dumps({
        "score": round(score, 2),
        "label": label,
        "details": f"Found {bull_count} positive keywords and {bear_count} negative keywords."
    }, indent=2)
