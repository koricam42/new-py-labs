"""
Name: Lab 16
Author: Jordan Mensah
Purpose: Parse data from OHUR.csv and generate a time series plot as an image using matplotlib
Starter Code (r):

Date: 12/4/26
"""
import csv
from datetime import datetime
from pathlib import Path
import matplotlib.pyplot as plt

def main() -> None:
    """Read OHUR.csv and extract unemployment rates into an image"""
    path = Path("OHUR.csv") 
    lines = path.read_text().splitlines()

    reader = csv.reader(lines)
    header_row = next(reader)

    for index, column_header in enumerate(header_row):
        print(index, column_header)

    dates, rates = [], []
    for row in reader:
        try:
            current_date = datetime.strptime(row[0], "%Y-%m-%d")
            rate = float(row[1])
        except ValueError:
            print(f"Missing or invalid data for row {row}")
        else:
            dates.append(current_date)
            rates.append(rate)
            

    plt.style.use('seaborn-v0_8')
    fig, ax = plt.subplots()
    
    ax.plot(dates, rates, color='darkcyan')
    ax.set_title("Ohio Unemployment Rate (By Month): 1976-2022", fontsize=20)
    ax.set_xlabel("Date", fontsize=14)
    ax.set_ylabel("Unemp Rate", fontsize=14)
    ax.tick_params(labelsize=14)

    plt.show()


    
if __name__ == '__main__':
    main()