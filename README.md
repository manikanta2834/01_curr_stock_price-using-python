# 01_curr_stock_price-using-python
PYTHON PROJECT
📊 Live Stock Price Tracker

A simple Python-based Stock Price Tracker that fetches real-time stock prices using Yahoo Finance (yfinance library).
Supports US Stocks, Indian Stocks, Crypto, and Indexes.
The stock list is stored in a CSV file (symbols.csv) for easy customization.


---

🚀 Features

✅ Live stock price tracking (auto-refresh every 5 seconds).

✅ Preloaded list of popular US, Indian, and Crypto stock symbols.

✅ User-friendly menu with Exit option.

✅ Easily extendable via symbols.csv (add your own stocks).

✅ Clean and professional console output.



---

📂 Project Structure

📦 Stock-Price-Tracker
 ┣ 📜 stock_tracker.py     # Main Python script
 ┣ 📜 symbols.csv          # Stock symbols (editable)
 ┗ 📜 README.md            # Project documentation


---

🛠️ Installation & Setup

1️⃣ Clone the Repository

git clone https://github.com/your-username/stock-price-tracker.git
cd stock-price-tracker

2️⃣ Install Requirements

pip install yfinance

3️⃣ Add Stock Symbols

Edit symbols.csv to include your favorite stocks:

symbol,name
AAPL,Apple
TSLA,Tesla
RELIANCE.NS,Reliance Industries
BTC-USD,Bitcoin

4️⃣ Run the Tracker

python stock_tracker.py


---

📊 Example Usage

📊 Available Stock Symbols:

--- US Stocks ---
AAPL         → Apple
MSFT         → Microsoft
GOOGL        → Alphabet (Google)
...

--- Indian Stocks (NSE) ---
RELIANCE.NS  → Reliance Industries
TCS.NS       → Tata Consultancy Services
...

Enter the stock symbol: AAPL

Tracking: AAPL (Apple)
Current price: $187.45
Press Ctrl + C to stop tracking this stock.


---

🔧 Customization

To add new stocks, just edit symbols.csv.

Format:

symbol,name
SYMBOL,Company Name

Example:

IBM,IBM Corporation
WIPRO.NS,Wipro Ltd
DOGE-USD,Dogecoin



---

🖼️ Demo Screenshot
<img width="1310" height="829" alt="Screenshot 2025-10-02 221931" src="https://github.com/user-attachments/assets/138a67bf-4d04-4c4b-b45d-9a0dc9c9f714" />



<img width="927" height="762" alt="Screenshot 2025-10-02 222017" src="https://github.com/user-attachments/assets/ccb59262-6c0e-4132-ac93-28f40cc41a7f" />



---

🤝 Contributing

Pull requests are welcome! If you’d like to contribute:

1. Fork the repo


2. Create a new branch (feature-new)


3. Commit your changes


4. Open a Pull Request




---

📜 License

This project is licensed under the MIT License – feel free to use, modify, and share.
