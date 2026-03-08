import argparse
import yfinance as yf
import pandas as pd
import sys
import os

def download_stock_data(ticker_symbol: str, output_dir: str = "."):
    """
    Downloads all available historical daily candle data for a given stock ticker.
    """
    print(f"Fetching data for {ticker_symbol}...")
    ticker = yf.Ticker(ticker_symbol)
    
    # Download all available daily data (period="max", interval="1d")
    df = ticker.history(period="max", interval="1d")
    
    if df.empty:
        print(f"Error: No data found for ticker '{ticker_symbol}'. It may be delisted or invalid.")
        sys.exit(1)
        
    print(f"Found {len(df)} days of data. Available from {df.index.min().strftime('%Y-%m-%d')} to {df.index.max().strftime('%Y-%m-%d')}.")
    
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, f"{ticker_symbol}_daily_data.csv")
    
    # Reset index so Date becomes a column
    df.reset_index(inplace=True)
    df.to_csv(output_path, index=False)
    
    print(f"Data successfully saved to {output_path}")

def main():
    parser = argparse.ArgumentParser(description="Download historical daily candle data for a stock from yfinance (all available data).")
    parser.add_argument("ticker", type=str, help="The stock ticker symbol (e.g., AAPL, MSFT, TSLA)")
    parser.add_argument("-o", "--output", type=str, default=".", help="Output directory to save the CSV file (default: current directory)")
    
    args = parser.parse_args()
    
    download_stock_data(args.ticker, args.output)

if __name__ == "__main__":
    main()
