import yfinance as yf

msft = yf.Ticker("MSFT")
msft_data = msft.history(period="1mo")

print(msft_data.head(20))