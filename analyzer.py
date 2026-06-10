import yfinance as yf
import pandas as pd

def get_stock_info(ticker: str):
    stock = yf.Ticker(ticker)
    info = stock.info
    return {
        "Ticker": ticker,
        "Name": info.get("shortName", "N/A"),
        "Price": info.get("currentPrice") or info.get("regularMarketPrice"),
        "P/E": info.get("trailingPE"),
        "EPS": info.get("trailingEps"),
        "MarketCap": info.get("marketCap"),
        "DividendYield": info.get("dividendYield"),
        "52WeekHigh": info.get("fiftyTwoWeekHigh"),
        "52WeekLow": info.get("fiftyTwoWeekLow"),
        "Sector": info.get("sector"),
        "Industry": info.get("industry"),
    }

def get_historical_data(ticker: str, start: str, end: str):
    stock = yf.Ticker(ticker)
    df = stock.history(start=start, end=end, interval="1d")
    df["Return"] = df["Close"].pct_change()
    df["Volatility"] = df["Return"].rolling(30).std()
    df["MA50"] = df["Close"].rolling(50).mean()
    df["MA200"] = df["Close"].rolling(200).mean()
    return df
