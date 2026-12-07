"""
Name: Lab 16
Author: Jordan Mensah
Purpose: Parse data from OHUR.csv and generate a time series plot as an image using matplotlib
Starter Code (references):
Python Crash Course Textbook: https://learning.oreilly.com/library/view/python-crash-course/9781098156664/c17.xhtml
Graph Styles: https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html
Lab Guidelines/Requirements and Examples: TBA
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

    date_index, rate_index = 0, 1
    for index, column_header in enumerate(header_row):
        if column_header == "DATE":
            date_index = index
        elif column_header == "OHUR":
            rate_index = index  

    dates, rates = [], []
    for row in reader:
        try:
            current_date = datetime.strptime(row[date_index], "%Y-%m-%d")
            rate = float(row[rate_index])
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

    plt.savefig("OHUR.png", bbox_inches='tight')
    plt.show()


    
if __name__ == '__main__':
    main()