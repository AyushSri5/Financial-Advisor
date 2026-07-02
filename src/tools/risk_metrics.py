import json
import logging
import numpy as np
import pandas as pd
import yfinance as yf
from langchain.tools import tool

logger = logging.getLogger("financial_advisory.tools.risk_metrics")

@tool
def calculate_var(ticker: str, confidence: float = 0.95, period: str = "1y") -> str:
    """
    Value at Risk using historical simulation.
    
    Args:
        ticker: The stock ticker symbol
        confidence: Confidence level (e.g., 0.95 for 95%)
        period: Time period (e.g., '1y')
        
    Returns:
        JSON string with VaR metric.
    """
    try:
        data = yf.download(ticker, period=period)
        if data.empty:
            return f"No data for {ticker}"
            
        prices = data['Close'].dropna()
        daily_returns = prices.pct_change().dropna()
        
        # Historical simulation VaR
        var = np.percentile(daily_returns, (1 - confidence) * 100)
        
        return json.dumps({
            "ticker": ticker,
            "confidence_level": confidence,
            "period": period,
            "daily_var_pct": round(float(var * 100), 2)
        }, indent=2)
    except Exception as e:
        logger.error(f"Error calculating VaR: {e}")
        return f"Error: {str(e)}"

@tool
def calculate_max_drawdown(ticker: str, period: str = "1y") -> str:
    """
    Maximum drawdown from peak, with dates.
    
    Args:
        ticker: The stock ticker symbol
        period: Time period (e.g., '1y')
        
    Returns:
        JSON string with max drawdown.
    """
    try:
        data = yf.download(ticker, period=period)
        if data.empty:
            return f"No data for {ticker}"
            
        prices = data['Close'].dropna()
        rolling_max = prices.cummax()
        drawdowns = (prices - rolling_max) / rolling_max
        max_drawdown = drawdowns.min()
        
        return json.dumps({
            "ticker": ticker,
            "period": period,
            "max_drawdown_pct": round(float(max_drawdown * 100), 2)
        }, indent=2)
    except Exception as e:
        logger.error(f"Error calculating max drawdown: {e}")
        return f"Error: {str(e)}"

@tool
def stress_test(ticker: str, scenario: str) -> str:
    """
    Stress test against scenarios: 'market_crash', 'interest_rate_hike', 'recession', 'tech_bubble', 'mild_correction'.
    
    Args:
        ticker: The stock ticker symbol
        scenario: The stress scenario name
        
    Returns:
        JSON string with projected impact.
    """
    scenarios = {
        'market_crash': -30.0,
        'interest_rate_hike': -15.0,
        'recession': -25.0,
        'tech_bubble': -40.0,
        'mild_correction': -10.0
    }
    
    if scenario not in scenarios:
        return f"Unknown scenario. Choose from: {list(scenarios.keys())}"
        
    try:
        # Get beta to adjust scenario impact
        beta_json = calculate_beta.invoke({"ticker": ticker, "period": "1y"})
        beta_data = json.loads(beta_json)
        beta = beta_data.get("beta", 1.0)
        
        # Calculate impact based on beta
        market_drop = scenarios[scenario]
        projected_impact = market_drop * beta
        
        return json.dumps({
            "ticker": ticker,
            "scenario": scenario,
            "market_drop_pct": market_drop,
            "projected_impact_pct": round(projected_impact, 2)
        }, indent=2)
    except Exception as e:
        logger.error(f"Error in stress test: {e}")
        return f"Error: {str(e)}"

@tool
def calculate_beta(ticker: str, period: str = "1y") -> str:
    """
    Beta vs S&P 500 benchmark.
    
    Args:
        ticker: The stock ticker symbol
        period: Time period (e.g., '1y')
        
    Returns:
        JSON string with beta.
    """
    try:
        data = yf.download([ticker, "^GSPC"], period=period, group_by="ticker")
        if data.empty:
            return f"No data for {ticker}"
            
        stock_prices = data[ticker]['Close'].dropna() if ticker in data else pd.Series()
        market_prices = data['^GSPC']['Close'].dropna() if '^GSPC' in data else pd.Series()
        
        if stock_prices.empty or market_prices.empty:
            return json.dumps({"ticker": ticker, "beta": 1.0, "note": "Data missing, defaulting to 1.0"})
            
        stock_returns = stock_prices.pct_change().dropna()
        market_returns = market_prices.pct_change().dropna()
        
        # Align dates
        df = pd.concat([stock_returns, market_returns], axis=1).dropna()
        if len(df) < 10:
            return json.dumps({"ticker": ticker, "beta": 1.0, "note": "Insufficient data, defaulting to 1.0"})
            
        cov_matrix = np.cov(df.iloc[:, 0], df.iloc[:, 1])
        beta = cov_matrix[0, 1] / cov_matrix[1, 1]
        
        return json.dumps({
            "ticker": ticker,
            "benchmark": "S&P 500 (^GSPC)",
            "period": period,
            "beta": round(float(beta), 2)
        }, indent=2)
    except Exception as e:
        logger.error(f"Error calculating beta: {e}")
        return f"Error: {str(e)}"

@tool
def calculate_correlation_matrix(tickers: str, period: str = "1y") -> str:
    """
    Correlation matrix for comma-separated tickers.
    
    Args:
        tickers: Comma-separated tickers (e.g., 'AAPL,MSFT,GOOGL')
        period: Time period (e.g., '1y')
        
    Returns:
        JSON string with correlation matrix.
    """
    try:
        ticker_list = [t.strip().upper() for t in tickers.split(',')]
        if len(ticker_list) < 2:
            return "Please provide at least 2 tickers for correlation."
            
        data = yf.download(ticker_list, period=period, group_by="ticker")
        
        price_df = pd.DataFrame()
        for t in ticker_list:
            if t in data:
                price_df[t] = data[t]['Close']
                
        returns = price_df.pct_change().dropna()
        corr_matrix = returns.corr().round(2).to_dict()
        
        return json.dumps({
            "period": period,
            "correlation_matrix": corr_matrix
        }, indent=2)
    except Exception as e:
        logger.error(f"Error calculating correlation: {e}")
        return f"Error: {str(e)}"
