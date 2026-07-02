import logging
from src.storage.vectorstore import get_vectorstore
from langchain_core.documents import Document

logger = logging.getLogger("financial_advisory.seed")

def seed_knowledge_base():
    """Seed ChromaDB with foundational financial knowledge."""
    docs = [
        "Modern Portfolio Theory (MPT) argues that an investment's risk and return characteristics should not be viewed alone, but rather evaluated by how the investment affects the overall portfolio's risk and return.",
        "The Capital Asset Pricing Model (CAPM) describes the relationship between systematic risk and expected return for assets, particularly stocks. It is widely used throughout finance for pricing risky securities.",
        "The Efficient Market Hypothesis (EMH) states that asset prices fully reflect all available information. A direct implication is that it is impossible to 'beat the market' consistently on a risk-adjusted basis.",
        "Value at Risk (VaR) is a statistic that measures and quantifies the level of financial risk within a firm, portfolio or position over a specific time frame. It estimates how much a set of investments might lose (with a given probability).",
        "The Sharpe ratio measures the performance of an investment compared to a risk-free asset, after adjusting for its risk. It is defined as the difference between the returns of the investment and the risk-free return, divided by the standard deviation of the investment.",
        "Alpha is a measure of the active return on an investment, the performance of that investment compared with a suitable market index. An alpha of 1% means the investment's return on investment over a selected period of time was 1% better than the market during that same period.",
        "Beta is a measure of the volatility, or systematic risk, of a security or a portfolio in comparison to the entire market or a benchmark. A beta greater than 1 indicates the security's price is more volatile than the market.",
        "Sector rotation is an investment strategy involving the movement of money from one industry sector to another in an attempt to beat the market. It relies on the economic cycle.",
        "Dollar-cost averaging (DCA) is an investment strategy in which an investor divides up the total amount to be invested across periodic purchases of a target asset in an effort to reduce the impact of volatility on the overall purchase.",
        "Diversification is a corporate strategy to enter into a new market or industry in which the business doesn't currently operate, while also creating a new product for that new market. In finance, it is the process of allocating capital in a way that reduces the exposure to any one particular asset or risk.",
        "Bonds are fixed-income instruments that represent a loan made by an investor to a borrower. Equities (stocks) represent ownership in a company. A common portfolio allocation strategy balances riskier equities with more stable bonds.",
        "The risk-return tradeoff is the trading principle that links high risk with high reward. The appropriate risk-return tradeoff depends on a variety of factors including an investor's risk tolerance, the investor's years to retirement and the potential to replace lost funds.",
        "Market cycles, also known as stock market cycles, is a wide term referring to trends or patterns that emerge during different markets or business environments. A cycle is basically the period between a peak and a trough.",
        "Fundamental analysis is a method of evaluating a security in an attempt to assess its intrinsic value, by examining related economic, financial, and other qualitative and quantitative factors. Technical analysis evaluates investments by analyzing statistical trends gathered from trading activity.",
        "Asset correlation is a measure of how investments move in relation to one another. When assets move in the same direction at the same time, they are considered to be highly correlated. Diversification seeks to combine assets with low or negative correlation.",
        "Portfolio rebalancing is the process of realigning the weightings of a portfolio of assets. Rebalancing involves periodically buying or selling assets in a portfolio to maintain an original or desired level of asset allocation or risk."
    ]
    
    try:
        store = get_vectorstore("financial_knowledge")
        documents = [Document(page_content=text) for text in docs]
        store.add_documents(documents)
        logger.info(f"Successfully seeded knowledge base with {len(docs)} documents.")
    except Exception as e:
        logger.error(f"Failed to seed knowledge base: {e}")
        raise

if __name__ == '__main__':
    seed_knowledge_base()
