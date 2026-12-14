"""Week 1 tools: functions our agent can call instead of guessing."""
from distro import info
from distro import info
import yfinance as yf
from yfinance import ticker
from yfinance import ticker
from langchain_core.tools import tool


@tool
def get_price(ticker: str) -> dict:
    """Get the latest closing price and 1-month % change for an NSE stock.
    Use tickers like 'TCS.NS' or 'INFY.NS'."""
    hist = yf.Ticker(ticker).history(period="1mo")
    if hist.empty:
        return {"error": f"No data for {ticker}. Did you add .NS?"}
    last = float(hist["Close"].iloc[-1])
    first = float(hist["Close"].iloc[0])
    return {
        "ticker": ticker,
        "last_close": round(last, 2),
        "change_1m_pct": round((last / first - 1) * 100, 2),
    }


@tool
def get_ratios(ticker: str) -> dict:
    info = yf.Ticker(ticker).info
    margin = info.get("profitMargins")

    return {
        "ticker": ticker,
        "pe_ratio": info.get("trailingPE"),
        "profit_margin_pct": round(margin * 100, 2) if margin is not None else None,
        "debt_to_equity": info.get("debtToEquity"),
    }


TOOLS = [get_price, get_ratios]
