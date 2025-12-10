# Summary: GUI for Stock Manager

from datetime import datetime
from os import path
from tkinter import *
from tkinter import ttk
from tkinter import messagebox, simpledialog, filedialog
import stock_data
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData

class StockApp:
    def __init__(self):
        self.stock_list = []

        # create DB if not exist
        if path.exists("stocks.db") == False:
            stock_data.create_database()


        # Create Main Window
        self.root = Tk()
        self.root.title("Stock Manager")


        # Create Menu Bar

        self.menubar = Menu(self.root)

        # File Menu
        self.filemenu = Menu(self.menubar, tearoff=0)
        self.filemenu.add_command(label="Load Data", command=self.load)
        self.filemenu.add_command(label="Save Data", command=self.save)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Exit", command=self.root.quit)
        self.menubar.add_cascade(label="File", menu=self.filemenu)

        # Web Menu 
        self.webmenu = Menu(self.menubar, tearoff=0)
        self.webmenu.add_command(label="Scrape Data from Yahoo Finance", command=self.scrape_web_data)
        self.webmenu.add_command(label="Import CSV From Yahoo Finance", command=self.importCSV_web_data)
        self.menubar.add_cascade(label="Web", menu=self.webmenu)

        # Chart Menu
        self.chartmenu = Menu(self.menubar, tearoff=0)
        self.chartmenu.add_command(label="Display Chart", command=self.display_chart)
        self.menubar.add_cascade(label="Charts", menu=self.chartmenu)

        # Attach menu to window
        self.root.config(menu=self.menubar)

        # Layout Frames

        mainFrame = Frame(self.root)
        mainFrame.pack(fill=BOTH, expand=True, padx=10, pady=10)

        # Left side - Stock List
        leftFrame = Frame(mainFrame)
        leftFrame.pack(side=LEFT, fill=Y)

        Label(leftFrame, text="Stock List").pack()
        self.stockList = Listbox(leftFrame, width=20)
        self.stockList.pack(fill=Y)
        self.stockList.bind("<<ListboxSelect>>", self.update_data)

 
        # Tabs (Right Side)

        rightFrame = Frame(mainFrame)
        rightFrame.pack(side=LEFT, fill=BOTH, expand=True, padx=10)

        self.tabControl = ttk.Notebook(rightFrame)
        self.tabMain = Frame(self.tabControl)
        self.tabHistory = Frame(self.tabControl)
        self.tabReport = Frame(self.tabControl)

        self.tabControl.add(self.tabMain, text="Main")
        self.tabControl.add(self.tabHistory, text="History")
        self.tabControl.add(self.tabReport, text="Report")
        self.tabControl.pack(expand=1, fill="both")

        # Main Tab
        Label(self.tabMain, text="Add New Stock").grid(row=0, column=0, columnspan=2, pady=5)

        Label(self.tabMain, text="Symbol:").grid(row=1, column=0, sticky=E)
        self.addSymbolEntry = Entry(self.tabMain)
        self.addSymbolEntry.grid(row=1, column=1)

        Label(self.tabMain, text="Name:").grid(row=2, column=0, sticky=E)
        self.addNameEntry = Entry(self.tabMain)
        self.addNameEntry.grid(row=2, column=1)

        Label(self.tabMain, text="Shares:").grid(row=3, column=0, sticky=E)
        self.addSharesEntry = Entry(self.tabMain)
        self.addSharesEntry.grid(row=3, column=1)

        Button(self.tabMain, text="Add Stock", command=self.add_stock).grid(row=4, column=0, columnspan=2, pady=5)

        # Buy/Sell Section
        Label(self.tabMain, text="Buy/Sell Shares").grid(row=5, column=0, columnspan=2, pady=10)
        Label(self.tabMain, text="Shares:").grid(row=6, column=0, sticky=E)
        self.updateSharesEntry = Entry(self.tabMain)
        self.updateSharesEntry.grid(row=6, column=1)

        Button(self.tabMain, text="Buy", command=self.buy_shares).grid(row=7, column=0, pady=5)
        Button(self.tabMain, text="Sell", command=self.sell_shares).grid(row=7, column=1)

        Button(self.tabMain, text="Delete Stock", command=self.delete_stock).grid(row=8, column=0, columnspan=2, pady=10)


        # History Tab
        self.headingLabel = Label(self.tabHistory, text="Select a stock to view history")
        self.headingLabel.pack()

        self.dailyDataList = Text(self.tabHistory, height=20, width=60)
        self.dailyDataList.pack()


        # Report Tab
        self.stockReport = Text(self.tabReport, height=20, width=60)
        self.stockReport.pack()

        # Start GUI
        self.root.mainloop()


    # Functional Code Section

    def load(self):
        self.stockList.delete(0, END)
        stock_data.load_stock_data(self.stock_list)
        sortStocks(self.stock_list)
        for stock in self.stock_list:
            self.stockList.insert(END, stock.symbol)
        messagebox.showinfo("Load Data", "Data Loaded")

    def save(self):
        stock_data.save_stock_data(self.stock_list)
        messagebox.showinfo("Save Data", "Data Saved")

    def update_data(self, evt):
        if self.stockList.curselection():
            self.display_stock_data()

    # Display Daily Data + Report
    def display_stock_data(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                self.headingLabel["text"] = stock.name + " - " + str(stock.shares) + " Shares"
                self.dailyDataList.delete("1.0", END)
                self.stockReport.delete("1.0", END)

                self.dailyDataList.insert(END, "- Date -   - Price -   - Volume -\n")
                self.dailyDataList.insert(END, "=================================\n")

                for daily_data in stock.DataList:
                    row = daily_data.date.strftime("%m/%d/%y") + "   " + \
                          '${:0,.2f}'.format(daily_data.close) + "   " + str(daily_data.volume) + "\n"
                    self.dailyDataList.insert(END, row)

                # Simple report: total value = shares * last close
                if stock.DataList:
                    last_close = stock.DataList[-1].close
                    total_value = stock.shares * last_close
                    self.stockReport.insert(END, f"Latest Price: ${last_close:,.2f}\n")
                    self.stockReport.insert(END, f"Shares: {stock.shares}\n")
                    self.stockReport.insert(END, f"Total Value: ${total_value:,.2f}\n")

    # Add Stock
    def add_stock(self):
        if self.addSymbolEntry.get() == "":
            messagebox.showerror("Error", "Symbol cannot be empty")
            return

        new_stock = Stock(self.addSymbolEntry.get(),
                          self.addNameEntry.get(),
                          float(self.addSharesEntry.get()))
        self.stock_list.append(new_stock)
        self.stockList.insert(END, self.addSymbolEntry.get())

        self.addSymbolEntry.delete(0, END)
        self.addNameEntry.delete(0, END)
        self.addSharesEntry.delete(0, END)

    # Buy Shares
    def buy_shares(self):
        if not self.stockList.curselection():
            return
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.buy(float(self.updateSharesEntry.get()))
        messagebox.showinfo("Buy Shares", "Shares Purchased")
        self.updateSharesEntry.delete(0, END)

    # Sell Shares
    def sell_shares(self):
        if not self.stockList.curselection():
            return
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.sell(float(self.updateSharesEntry.get()))
        messagebox.showinfo("Sell Shares", "Shares Sold")
        self.updateSharesEntry.delete(0, END)

    # Delete Stock
    def delete_stock(self):
        if not self.stockList.curselection():
            return
        idx = self.stockList.curselection()[0]
        symbol = self.stockList.get(idx)

        # remove from internal list
        for s in self.stock_list:
            if s.symbol == symbol:
                self.stock_list.remove(s)
                break

        # remove from GUI
        self.stockList.delete(idx)

        # clear display
        self.dailyDataList.delete("1.0", END)
        self.stockReport.delete("1.0", END)
        self.headingLabel["text"] = "Select a stock to view history"

        messagebox.showinfo("Delete", f"{symbol} deleted")

    # Web Scraping
    def scrape_web_data(self):
        dateFrom = simpledialog.askstring("Starting Date", "Enter Starting Date (m/d/yy)")
        dateTo = simpledialog.askstring("Ending Date", "Enter Ending Date (m/d/yy)")

        try:
            stock_data.retrieve_stock_web(dateFrom, dateTo, self.stock_list)
        except:
            messagebox.showerror("Error", "Chrome Driver not found or data unavailable")
            return

        self.display_stock_data()
        messagebox.showinfo("Web Data", "Data Retrieved")

    # CSV Import
    def importCSV_web_data(self):
        symbol = self.stockList.get(self.stockList.curselection())
        filename = filedialog.askopenfilename(
            title="Select CSV to Import",
            filetypes=[('Yahoo Finance CSV', '*.csv')]
        )

        if filename:
            stock_data.import_stock_web_csv(self.stock_list, symbol, filename)
            self.display_stock_data()
            messagebox.showinfo("Import Complete", f"{symbol} data imported.")

    # Chart
    def display_chart(self):
        symbol = self.stockList.get(self.stockList.curselection())
        display_stock_chart(self.stock_list, symbol)


def main():
    app = StockApp()


if __name__ == "__main__":
    main()
