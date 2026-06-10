import analyzer
import screener
import utils
import os
import pandas as pd

def test_analyzer():
    print("Testing analyzer...")
    ticker = "AAPL"
    info = analyzer.get_stock_info(ticker)
    assert info["Ticker"] == ticker
    assert "Name" in info
    print(f"Analyzer test passed for {ticker}.")

    df = analyzer.get_historical_data(ticker, "2023-01-01", "2023-12-31")
    assert not df.empty
    assert "MA50" in df.columns
    assert "MA200" in df.columns
    print(f"Historical data test passed for {ticker}.")

def test_screener():
    print("Testing screener...")
    tickers = ["AAPL", "MSFT", "KO"]
    # Relax criteria to ensure some results
    df = screener.screen_stocks(tickers, max_pe=100.0, min_div_yield=0.0, min_market_cap=1_000_000)
    assert not df.empty
    print("Screener test passed.")

def test_utils():
    print("Testing utils...")
    assert utils.validate_date("2023-01-01") == True
    assert utils.validate_date("2023-13-01") == False
    print("Utils test passed.")

def test_outputs():
    print("Testing outputs...")
    if not os.path.exists("output"):
        os.makedirs("output")
    
    df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
    utils.save_dataframe_to_csv(df, "output/test_output.csv")
    assert os.path.exists("output/test_output.csv")
    print("Outputs test passed.")

if __name__ == "__main__":
    try:
        test_analyzer()
        test_screener()
        test_utils()
        test_outputs()
        print("\nAll tests passed successfully!")
    except Exception as e:
        print(f"\nTest failed: {e}")
        exit(1)
