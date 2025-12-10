# Console version of Stock Manager

from datetime import datetime
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart
from os import path
import stock_data


# Main Menu
def main_menu(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Stock Analyzer ---")
        print("1 - Manage Stocks (Add, Update, Delete, List)")
        print("2 - Add Daily Stock Data (Date, Price, Volume)")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data (Save, Load, Retrieve)")
        print("0 - Exit Program")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","5","0"]:
            option = input("Invalid. Enter Menu Option: ")
        if option == "1":
            manage_stocks(stock_list)
        elif option == "2":
            add_stock_data(stock_list)
        elif option == "3":
            display_report(stock_list)
        elif option == "4":
            display_chart(stock_list)
        elif option == "5":
            manage_data(stock_list)
        else:
            clear_screen()
            print("Goodbye")


# Manage Stocks
def manage_stocks(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Stocks ---")
        print("1 - Add Stock")
        print("2 - Update Shares")
        print("3 - Delete Stock")
        print("4 - List Stocks")
        print("0 - Exit Manage Stocks")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","0"]:
            option = input("Invalid. Enter Menu Option: ")
        if option == "1":
            add_stock(stock_list)
        elif option == "2":
            update_shares(stock_list)
        elif option == "3":
            delete_stock(stock_list)
        elif option == "4":
            list_stocks(stock_list)
        else:
            print("Returning to Main Menu")
            break


# Add new stock
def add_stock(stock_list):
    symbol = input("Enter Stock Symbol: ").upper()
    if not symbol:
        print("Symbol cannot be empty")
        input("Press Enter to continue...")
        return
    name = input("Enter Stock Name: ")
    try:
        shares = float(input("Enter number of shares: "))
    except ValueError:
        print("Invalid number")
        input("Press Enter to continue...")
        return
    new_stock = Stock(symbol, name, shares)
    stock_list.append(new_stock)
    print(f"{symbol} added with {shares} shares.")
    input("Press Enter to continue...")


# Buy/Sell Shares
def update_shares(stock_list):
    if not stock_list:
        print("No stocks available.")
        input("Press Enter to continue...")
        return
    list_stocks(stock_list)
    symbol = input("Select stock symbol to update: ").upper()
    stock = next((s for s in stock_list if s.symbol == symbol), None)
    if not stock:
        print("Stock not found")
        input("Press Enter to continue...")
        return

    option = input("Buy or Sell? (b/s): ").lower()
    try:
        amount = float(input("Enter number of shares: "))
    except ValueError:
        print("Invalid number")
        input("Press Enter to continue...")
        return

    if option == "b":
        stock.buy(amount)
        print(f"Bought {amount} shares of {symbol}")
    elif option == "s":
        stock.sell(amount)
        print(f"Sold {amount} shares of {symbol}")
    else:
        print("Invalid option")
    input("Press Enter to continue...")


# Delete stock
def delete_stock(stock_list):
    if not stock_list:
        print("No stocks available.")
        input("Press Enter to continue...")
        return
    list_stocks(stock_list)
    symbol = input("Enter stock symbol to delete: ").upper()
    stock = next((s for s in stock_list if s.symbol == symbol), None)
    if stock:
        stock_list.remove(stock)
        print(f"{symbol} deleted.")
    else:
        print("Stock not found.")
    input("Press Enter to continue...")


# List stocks
def list_stocks(stock_list):
    print("Current Stocks:")
    for stock in stock_list:
        print(f"{stock.symbol} - {stock.name} - {stock.shares} shares")
    input("Press Enter to continue...")


# Add daily stock data
def add_stock_data(stock_list):
    if not stock_list:
        print("No stocks available.")
        input("Press Enter to continue...")
        return
    list_stocks(stock_list)
    symbol = input("Select stock symbol: ").upper()
    stock = next((s for s in stock_list if s.symbol == symbol), None)
    if not stock:
        print("Stock not found")
        input("Press Enter to continue...")
        return
    try:
        date = datetime.strptime(input("Enter date (m/d/yy): "), "%m/%d/%y")
        close = float(input("Enter closing price: "))
        volume = int(input("Enter volume: "))
    except ValueError:
        print("Invalid input")
        input("Press Enter to continue...")
        return
    stock.DataList.append(DailyData(date, close, volume))
    print(f"Data added for {symbol}")
    input("Press Enter to continue...")


# Display report
def display_report(stock_list):
    print("Stock Report ---")
    for stock in stock_list:
        if stock.DataList:
            last_close = stock.DataList[-1].close
            total_value = last_close * stock.shares
            print(f"{stock.symbol}: {stock.shares} shares, Last Price: ${last_close:.2f}, Total Value: ${total_value:.2f}")
        else:
            print(f"{stock.symbol}: {stock.shares} shares, No daily data")
    input("Press Enter to continue...")


# Display chart
def display_chart(stock_list):
    if not stock_list:
        print("No stocks available.")
        input("Press Enter to continue...")
        return
    list_stocks(stock_list)
    symbol = input("Select stock symbol to display chart: ").upper()
    display_stock_chart(stock_list, symbol)


# Manage data
def manage_data(stock_list):
    while True:
        print("Manage Data Menu ---")
        print("1 - Load Data")
        print("2 - Save Data")
        print("3 - Retrieve from Web")
        print("4 - Import CSV")
        print("0 - Exit")
        option = input("Option: ")
        if option == "1":
            stock_data.load_stock_data(stock_list)
            print("Data loaded")
        elif option == "2":
            stock_data.save_stock_data(stock_list)
            print("Data saved")
        elif option == "3":
            retrieve_from_web(stock_list)
        elif option == "4":
            import_csv(stock_list)
        elif option == "0":
            break
        else:
            print("Invalid option")
        input("Press Enter to continue...")


# Retrieve stock data from web
def retrieve_from_web(stock_list):
    from_date = input("Enter Starting Date (m/d/yy): ")
    to_date = input("Enter Ending Date (m/d/yy): ")
    try:
        stock_data.retrieve_stock_web(from_date, to_date, stock_list)
        print("Web data retrieved successfully")
    except:
        print("Error retrieving data")
    input("Press Enter to continue...")


# Import CSV data
def import_csv(stock_list):
    symbol = input("Enter stock symbol to import CSV: ").upper()
    filename = input("Enter CSV filename (path): ")
    if filename:
        try:
            stock_data.import_stock_web_csv(stock_list, symbol, filename)
            print(f"{symbol} data imported from CSV")
        except:
            print("Error importing CSV")
    input("Press Enter to continue...")


# Program start
def main():
    # Check database
    if not path.exists("stocks.db"):
        stock_data.create_database()
    stock_list = []
    main_menu(stock_list)


if __name__ == "__main__":
    main()
