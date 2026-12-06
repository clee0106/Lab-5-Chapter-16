"""
Program: Ohio Unemployment Data
Author: Colin Lee
Purpose: Read Ohio unemployment data from a CSV file and display it using a line graph.
Starter Code: None
Date: December 6, 2026
"""

import csv
from datetime import datetime
import matplotlib.pyplot as plt

# Create lists for dates and unemployment rates.
dates = []
unemployment_rates = []

# Read the CSV file.
with open("OHUR.csv") as file:
    reader = csv.reader(file)
    header_row = next(reader)

    # Identify the column names and their indexes.
    columns = {}
    for index, column_header in enumerate(header_row):
        columns[column_header] = index

    # Convert and store the data.
    for row in reader:
        try:
            date = datetime.strptime(row[columns["DATE"]], "%Y-%m-%d")
            rate = float(row[columns["OHUR"]])
        except (ValueError, IndexError):
            continue
        else:
            dates.append(date)
            unemployment_rates.append(rate)

# Create the unemployment line graph.
plt.figure(figsize=(12, 6))
plt.plot(dates, unemployment_rates, color="blue")

# Format the graph.
plt.title("Ohio Unemployment (by Month): 1976 - 2022")
plt.xlabel("Date")
plt.ylabel("Unemp Rate (%)")
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save and display the graph.
plt.savefig("ohio_unemployment.png", dpi=300)
plt.show()