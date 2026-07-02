import json
import logging
import yfinance as yf
from langchain.tools import tool

logger = logging.getLogger("financial_advisory.tools.market_data")

@tool
def get_stock_price(ticker: str) -> str:
    """
    Get current price, change%, volume, PE ratio, market cap, and 52w high/low for a ticker.
    
    Args:
        ticker: The stock ticker symbol (e.g., 'AAPL')
        
    Returns:
        JSON string of stock data or error message.
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        # Sometimes 'currentPrice' is not available, fallback to 'regularMarketPrice' or 'previousClose'
        price = info.get("currentPrice") or info.get("regularMarketPrice") or info.get("previousClose")
        prev_close = info.get("previousClose")
        
        change_pct = None
        if price and prev_close:
            change_pct = ((price - prev_close) / prev_close) * 100
            
        data = {
            "ticker": ticker.upper(),
            "price": price,
            "change_pct": round(change_pct, 2) if change_pct else None,
            "volume": info.get("volume"),
            "pe_ratio": info.get("trailingPE"),
            "market_cap": info.get("marketCap"),
            "52w_high": info.get("fiftyTwoWeekHigh"),
            "52w_low": info.get("fiftyTwoWeekLow")
        }
        return json.dumps(data, indent=2)
    except Exception as e:
        logger.error(f"Error fetching data for {ticker}: {e}")
        return f"Error retrieving data for {ticker}: {str(e)}"

@tool
def get_sector_performance() -> str:
    """
    Get performance of major sector ETFs (XLK, XLF, XLV, XLE, XLY, XLP, XLI, XLB, XLU, XLRE, XLC).
    
    Returns:
        JSON string of sector ETF performances.
    """
    sectors = {
        "Technology": "XLK",
        "Financials": "XLF",
        "Healthcare": "XLV",
        "Energy": "XLE",
        "Consumer Discretionary": "XLY",
        "Consumer Staples": "XLP",
        "Industrials": "XLI",
        "Materials": "XLB",
        "Utilities": "XLU",
        "Real Estate": "XLRE",
        "Communication Services": "XLC"
    }
    
    results = {}
    try:
        tickers = list(sectors.values())
        data = yf.download(tickers, period="5d", group_by="ticker")
        
        for name, ticker in sectors.items():
            try:
                # Calculate simple 5-day change
                if ticker in data and not data[ticker].empty:
                    prices = data[ticker]['Close'].dropna()
                    if len(prices) >= 2:
                        first = prices.iloc[0]
                        last = prices.iloc[-1]
                        change = ((last - first) / first) * 100
                        results[name] = round(change, 2)
            except Exception:
                continue
                
        return json.dumps({"period": "5d_change_pct", "performance": results}, indent=2)
    except Exception as e:
        logger.error(f"Error fetching sector performance: {e}")
        return f"Error fetching sector data: {str(e)}"

@tool
def get_market_indices() -> str:
    """
    Get S&P 500 (^GSPC), NASDAQ (^IXIC), Dow Jones (^DJI), Russell 2000 (^RUT) current levels and daily change.
    
    Returns:
        JSON string of index performances.
    """
    indices = {
        "S&P 500": "^GSPC",
        "NASDAQ": "^IXIC",
        "Dow Jones": "^DJI",
        "Russell 2000": "^RUT"
    }
    
    results = {}
    try:
        tickers = list(indices.values())
        data = yf.download(tickers, period="2d", group_by="ticker")
        
        for name, ticker in indices.items():
            try:
                if ticker in data and not data[ticker].empty:
                    prices = data[ticker]['Close'].dropna()
                    if len(prices) >= 2:
                        prev = prices.iloc[0]
                        curr = prices.iloc[-1]
                        change = ((curr - prev) / prev) * 100
                        results[name] = {
                            "level": round(curr, 2),
                            "change_pct": round(change, 2)
                        }
            except Exception:
                continue
                
        return json.dumps(results, indent=2)
    except Exception as e:
        logger.error(f"Error fetching index performance: {e}")
        return f"Error fetching index data: {str(e)}"

@tool
def get_historical_prices(ticker: str, period: str = "1mo") -> str:
    """
    Get historical price data.
    
    Args:
        ticker: The stock ticker symbol (e.g., 'AAPL')
        period: Period string (e.g., '1mo', '3mo', '1y', 'ytd')
        
    Returns:
        JSON string of historical prices (downsampled for size limits).
    """
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period=period)
        
        if hist.empty:
            return f"No historical data found for {ticker} over {period}"
            
        # Downsample to max 10 points to avoid overflowing LLM context
        step = max(1, len(hist) // 10)
        hist = hist.iloc[::step]
        
        prices = {}
        for date, row in hist.iterrows():
            date_str = date.strftime("%Y-%m-%d")
            prices[date_str] = round(row["Close"], 2)
            
        return json.dumps({
            "ticker": ticker.upper(),
            "period": period,
            "prices": prices
        }, indent=2)
    except Exception as e:
        logger.error(f"Error fetching historical data for {ticker}: {e}")
        return f"Error fetching historical data for {ticker}: {str(e)}"
