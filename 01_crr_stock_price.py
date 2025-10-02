# Live Stock Price Tracker with Symbol Hints + Exit Option
# Install: pip install yfinance

import yfinance as yf
import time
import os

# Common Stock Symbols
symbols = {
    "US Stocks": {
        "AAPL": "Apple",
        "MSFT": "Microsoft",
        "GOOGL": "Alphabet (Google)",
        "AMZN": "Amazon",
        "TSLA": "Tesla",
        "META": "Meta (Facebook)",
        "NFLX": "Netflix"
    },
    "Indian Stocks (NSE)": {
        "RELIANCE.NS": "Reliance Industries",
        "TCS.NS": "Tata Consultancy Services",
        "INFY.NS": "Infosys",
        "HDFCBANK.NS": "HDFC Bank",
        "ICICIBANK.NS": "ICICI Bank",
        "SBIN.NS": "State Bank of India"
    },
    "Indexes & Crypto": {
        "^NSEI": "Nifty 50 Index",
        "^BSESN": "Sensex Index",
        "^GSPC": "S&P 500 Index",
        "BTC-USD": "Bitcoin (USD)",
        "ETH-USD": "Ethereum (USD)"
    }
}

while True:
    # Display available symbols
    print("\n📊 Available Stock Symbols:\n")
    for category, stocks in symbols.items():
        print(f"--- {category} ---")
        for sym, name in stocks.items():
            print(f"{sym:12} → {name}")
        print()
    print("Type EXIT to quit.\n")

    # Take user input
    symbol = input("Enter the stock symbol: ").upper()

    if symbol == "EXIT":
        print("Exiting Stock Tracker. Goodbye! 👋")
        break

    stock = yf.Ticker(symbol)

    try:
        while True:
            price = stock.history(period="1d")["Close"].iloc[-1]
            os.system("cls" if os.name == "nt" else "clear")
            print(f"Tracking: {symbol}")
            print(f"Current price of {symbol}: ${price:.2f}")
            print("\nPress Ctrl + C to stop tracking this stock.")
            time.sleep(5)  # refresh every 5 sec

    except IndexError:
        print("Invalid stock symbol or data not available.")
    except KeyboardInterrupt:
        print("\nStopped tracking this stock.\n")
        continue