import yfinance as yf

# Define ticker symbol
ticker_symbol1 = "AAPL"

# Create a ticker object
ticker = yf.Ticker(ticker_symbol1)

print(f"{ticker_symbol1} Info:")
print(ticker.info)

print(f"{ticker_symbol1} Calendar:")
print(ticker.calendar)

print(f"{ticker_symbol1} Quaterly Balance Sheet:")
print(ticker.quarterly_balance_sheet)

# Fetch historical market data
historical_data = ticker.history(period="1y")

# Fetch basic financials
financials = ticker.financials
print("\nFinancials:")
print(financials)

# Fetch stock actions like dividends and splits
actions = ticker.actions
print("\nStock Actions:")
print(actions)

ticker_symbol2 = "MSFT"
ticker2 = yf.Ticker(ticker_symbol2)

historical_data2 = ticker2.history(period="1mo")

# Display summary of fetched data
print(f"Summary of Historical Data for {ticker_symbol2}:")
print(historical_data2[['Open', 'High', 'Low', 'Close', 'Volume']])