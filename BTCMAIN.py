import requests
import time
import pandas as pd
from datetime import datetime
import tkinter as tk
from tkinter import messagebox
import threading

# Binance API endpoint for ticker prices
BINANCE_API_URL = "https://api.binance.com/api/v3/ticker/price"

# Cryptocurrencies to track (Binance symbols)
CRYPTO_SYMBOLS = {
    "BTCUSDT": "Bitcoin",
    "XRPUSDT": "Ripple",
    "DOGEUSDT": "Dogecoin",
    "SHIBUSDT": "Shiba Inu"
}

# Function to fetch real-time prices with error handling
def get_crypto_prices():
    try:
        response = requests.get(BINANCE_API_URL, timeout=5)  # Shorter timeout
        response.raise_for_status()  # Raise an error for bad status codes
        data = response.json()

        # Filter prices for the cryptocurrencies we're tracking
        prices = {}
        for item in data:
            if item["symbol"] in CRYPTO_SYMBOLS:
                prices[CRYPTO_SYMBOLS[item["symbol"]]] = float(item["price"])
        return prices
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch data: {e}")
        return None

# Function to update the GUI
def update_gui():
    global previous_prices, data

    # Fetch new prices in a separate thread
    def fetch_prices():
        prices = get_crypto_prices()
        if prices:
            prices["timestamp"] = datetime.now()
            data.append(prices)

            # Update price labels
            for crypto in CRYPTO_SYMBOLS.values():
                current_price = prices.get(crypto, 0)
                previous_price = previous_prices.get(crypto, current_price)
                price_change = current_price - previous_price

                # Set label color and text
                if price_change > 0:
                    price_labels[crypto].config(text=f"{crypto}: ${current_price:.4f} ▲", fg="green")
                elif price_change < 0:
                    price_labels[crypto].config(text=f"{crypto}: ${current_price:.4f} ▼", fg="red")
                else:
                    price_labels[crypto].config(text=f"{crypto}: ${current_price:.4f} -", fg="black")

            # Update previous prices
            previous_prices = prices

            # Calculate correlation matrix
            df = pd.DataFrame(data)
            df.set_index("timestamp", inplace=True)
            correlation = df.corr()

            # Update correlation labels
            for crypto in CRYPTO_SYMBOLS.values():
                if crypto != "Bitcoin":
                    correlation_labels[crypto].config(text=f"Correlation with Bitcoin: {correlation['Bitcoin'][crypto]:.2f}")

        else:
            # Show error message if data fetching fails
            messagebox.showerror("Error", "Failed to fetch data. Please check your internet connection.")

    # Start the API request in a separate thread
    threading.Thread(target=fetch_prices, daemon=True).start()

    # Schedule the next update
    root.after(1000, update_gui)  # Update every 1 second

# Initialize GUI
root = tk.Tk()
root.title("Crypto Price Tracker")
root.geometry("400x300")

# Create labels for prices and correlations
price_labels = {}
correlation_labels = {}
for crypto in CRYPTO_SYMBOLS.values():
    price_labels[crypto] = tk.Label(root, text=f"{crypto}: Loading...", font=("Arial", 12))
    price_labels[crypto].pack(pady=5)
    if crypto != "Bitcoin":
        correlation_labels[crypto] = tk.Label(root, text="Correlation with Bitcoin: -", font=("Arial", 10))
        correlation_labels[crypto].pack(pady=2)

# Initialize data storage
previous_prices = {}
data = []

# Start the GUI update loop
root.after(1000, update_gui)  # Start after 1 second

# Run the GUI
root.mainloop()