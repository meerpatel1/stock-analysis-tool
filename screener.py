import yfinance as yf
import pandas as pd

def screen_stocks(tickers: list, max_pe: float = 25.0, min_div_yield: float = 0.02, min_market_cap: int = 10_000_000_000):
    results = []
    for t in tickers:
        try:
            stock = yf.Ticker(t)
            info = stock.info
            pe = info.get("trailingPE")
            div_yield = info.get("dividendYield")
            price = info.get("currentPrice") or info.get("regularMarketPrice")
            market_cap = info.get("marketCap")

            if pe is None or div_yield is None or price is None or market_cap is None:
                continue

            if pe <= max_pe and div_yield >= min_div_yield and market_cap >= min_market_cap:
                results.append({
                    "Ticker": t,
                    "Price": price,
                    "P/E": pe,
                    "DivYield": div_yield,
                    "MarketCap": market_cap,
                })
        except Exception:
            continue

    df = pd.DataFrame(results)
    return df.sort_values("P/E")
