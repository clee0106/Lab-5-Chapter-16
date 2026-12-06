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

    # Display the column names and their indexes.
    for index, column_header in enumerate(header_row):
        print(index, column_header)

    # Convert and store the data.
    for row in reader:
        try:
            date = datetime.strptime(row[0], "%Y-%m-%d")
            rate = float(row[1])
        except (ValueError, IndexError):
            continue
        else:
            dates.append(date)
            unemployment_rates.append(rate)