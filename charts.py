import plotly.graph_objects as go
import pandas as pd

def plot_price_with_ma(ticker: str, df: pd.DataFrame):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Price", line=dict(color="blue")))
    fig.add_trace(go.Scatter(x=df.index, y=df["MA50"], name="MA50", line=dict(color="orange")))
    fig.add_trace(go.Scatter(x=df.index, y=df["MA200"], name="MA200", line=dict(color="green")))
    fig.update_layout(
        title=f"{ticker} Price with Moving Averages",
        xaxis_title="Date",
        yaxis_title="Price",
        template="plotly_white"
    )
    fig.write_html("output/chart.html")
    # fig.show() # Commented out for non-interactive environment

def plot_returns_distribution(ticker: str, df: pd.DataFrame):
    fig = go.Figure()
    fig.add_trace(go.Histogram(x=df["Return"].dropna(), nbinsx=50))
    fig.update_layout(
        title=f"{ticker} Returns Distribution",
        xaxis_title="Daily Return",
        yaxis_title="Frequency",
        template="plotly_white"
    )
    fig.write_html("output/returns_distribution.html")
    # fig.show() # Commented out for non-interactive environment
