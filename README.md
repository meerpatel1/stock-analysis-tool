# Stock Analysis Tool

A beginner-friendly Python stock analyzer using `yfinance`, `pandas`, `numpy`, `plotly`, and `streamlit`.

## Features

- **Single Stock Analysis**: Fetches live and historical data, displays key metrics, calculates moving averages and volatility, and generates interactive price and returns distribution charts.
- **Stock Screener**: Filters stocks from a provided list based on criteria like Max P/E, Min Dividend Yield, and Min Market Cap.

## Installation

1.  **Clone the repository (if applicable) or create the project structure**:

    ```bash
    mkdir stock_analysis_tool
    cd stock_analysis_tool
    mkdir data output
    # Place all Python files (main.py, analyzer.py, charts.py, screener.py, utils.py) in stock_analysis_tool/
    # Place tickers.csv in stock_analysis_tool/data/
    ```

2.  **Install dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

    Alternatively, you can install them manually:

    ```bash
    pip install yfinance pandas numpy plotly streamlit
    ```

## Usage

### Run the main application

To start the interactive stock analysis tool, run:

```bash
python main.py
```

Follow the on-screen prompts to choose between single stock analysis or the stock screener.

### Single Stock Analysis

When prompted, enter a stock ticker (e.g., `KO`, `AAPL`, `MSFT`), a start date (YYYY-MM-DD), and an end date (YYYY-MM-DD). The tool will display key metrics, historical data, and generate interactive charts.

### Stock Screener

The screener uses the `data/tickers.csv` file as its input. You can modify this file to include your desired list of tickers. When running the screener, you will be prompted to enter filtering criteria (Max P/E, Min Dividend Yield, Min Market Cap).

## Outputs

-   `output/stock_data.csv`: CSV file containing historical data for the analyzed stock.
-   `output/chart.html`: Interactive HTML chart of stock price with moving averages.
-   `output/returns_distribution.html`: Interactive HTML chart of returns distribution.
-   `output/screened_stocks.csv`: CSV file containing the results of the stock screener.

## Project Structure

```
stock_analysis_tool/
  main.py
  screener.py
  analyzer.py
  charts.py
  utils.py
  requirements.txt
  README.md
  data/
    tickers.csv
  output/
    stock_data.csv
    chart.html
    returns_distribution.html
    screened_stocks.csv
    .gitkeep
```

## Google Colab / Jupyter Notebook

This tool is designed to be compatible with Google Colab and Jupyter Notebook environments. Simply upload the files and install the dependencies as described above. The interactive prompts will work in these environments, and charts will be displayed inline or saved as HTML files.
