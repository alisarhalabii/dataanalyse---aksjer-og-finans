
import yfinance as yf
import matplotlib.pyplot as plt


tickers = ["NVDA" , "JPM" , "ASML"]


last_data= yf.download(tickers, start="2019-01-01", end="2025-01-01")["Close"]

plt.figure(figsize=(10,5))

for aksjer in tickers:
    plt.plot(last_data[aksjer], label=aksjer)


plt.title("Sammenligning av aksje priser")
plt.xlabel("Dato")
plt.ylabel("Pris")
plt.legend()
plt.show()

