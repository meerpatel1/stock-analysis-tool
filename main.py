import analyzer
import charts
import screener
import utils
import pandas as pd

def run_single_stock_analysis():
    print("\n=== Single Stock Analysis ===")
    ticker = input("Enter ticker (e.g., KO): ").strip().upper()
    start = input("Start date (YYYY-MM-DD): ").strip()
    end = input("End date (YYYY-MM-DD): ").strip()

    if not utils.validate_date(start) or not utils.validate_date(end):
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    info = analyzer.get_stock_info(ticker)
    df = analyzer.get_historical_data(ticker, start, end)

    print("\nStock Info:")
    for k, v in info.items():
        print(f"{k}: {v}")

    print("\nHistorical Data Sample:")
    print(df.tail())

    charts.plot_price_with_ma(ticker, df)
    charts.plot_returns_distribution(ticker, df)

    # Save data
    utils.save_dataframe_to_csv(df, "output/stock_data.csv")
    print("Charts saved to output/chart.html and output/returns_distribution.html")

def run_stock_screener():
    print("\n=== Stock Screener ===")
    tickers = utils.load_tickers_from_csv("data/tickers.csv")
    if not tickers:
        print("No tickers found in data/tickers.csv. Please populate the file.")
        return

    max_pe = float(input("Enter Max P/E (e.g., 25.0): ") or 25.0)
    min_div_yield = float(input("Enter Min Dividend Yield (e.g., 0.02): ") or 0.02)
    min_market_cap = int(input("Enter Min Market Cap (e.g., 10000000000 for 10B): ") or 10_000_000_000)

    screened_df = screener.screen_stocks(tickers, max_pe, min_div_yield, min_market_cap)

    print("\nScreening Results:")
    print(screened_df)
    utils.save_dataframe_to_csv(screened_df, "output/screened_stocks.csv")

def main():
    print("=== Stock Analysis Tool ===")
    while True:
        print("\nSelect an option:")
        print("1. Single Stock Analysis")
        print("2. Stock Screener")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == '1':
            run_single_stock_analysis()
        elif choice == '2':
            run_stock_screener()
        elif choice == '3':
            print("Exiting tool. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
