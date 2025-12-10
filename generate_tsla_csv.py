import csv
from datetime import datetime, timedelta
import random

def generate_tsla_history_csv(filename="tsla_history.csv", days=30):
    today = datetime.today()
    data = []

    # Generate 30 days of mock price data
    price = 240.0  # starting price (approx TSLA)
    
    for i in range(days):
        date = today - timedelta(days=i)
        
        # Create price movement
        open_price = round(price + random.uniform(-3, 3), 2)
        close_price = round(open_price + random.uniform(-4, 4), 2)
        high_price = round(max(open_price, close_price) + random.uniform(0, 2), 2)
        low_price = round(min(open_price, close_price) - random.uniform(0, 2), 2)
        volume = random.randint(60000000, 120000000)

        # Store row
        data.append([
            date.strftime("%Y-%m-%d"),
            open_price,
            high_price,
            low_price,
            close_price,
            volume
        ])

        # update price for next day
        price = close_price

    # Write CSV
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Open", "High", "Low", "Close", "Volume"])
        writer.writerows(data[::-1])   # reverse to chronological order

    print(f"CSV file '{filename}' generated successfully!")

# Run it
generate_tsla_history_csv()
