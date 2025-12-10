# Helper Functions

import matplotlib.pyplot as plt
from os import system, name

# Function to Clear the Screen
def clear_screen():
    if name == "nt":  # User is running Windows
        _ = system('cls')
    else:  # User is running Linux or Mac
        _ = system('clear')


# Function to sort the stock list (alphabetical)
def sortStocks(stock_list):
    # Sort by stock symbol A → Z
    stock_list.sort(key=lambda stock: stock.symbol)


# Function to sort daily stock data (oldest to newest) for all stocks
def sortDailyData(stock_list):
    for stock in stock_list:
        stock.DataList.sort(key=lambda d: d.date)


# Function to create stock chart
def display_stock_chart(stock_list, symbol):
    # Find stock object
    for stock in stock_list:
        if stock.symbol == symbol:

            # Sort the data (important)
            stock.DataList.sort(key=lambda d: d.date)

            # Prepare lists
            dates = [d.date for d in stock.DataList]
            prices = [d.close for d in stock.DataList]

            if len(dates) == 0:
                print("No historical data available.")
                return

            # Plot chart
            plt.figure(figsize=(10, 5))
            plt.plot(dates, prices, marker="o")
            plt.title(f"{symbol} - Price History")
            plt.xlabel("Date")
            plt.ylabel("Closing Price")
            plt.grid(True)
            plt.tight_layout()
            plt.show()

            return

    print("Stock not found.")
