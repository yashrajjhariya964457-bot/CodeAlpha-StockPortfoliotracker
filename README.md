# 📈 Stock Portfolio Tracker

A simple command-line Python app that calculates the total value of a stock portfolio using predefined prices. Built as **Task 2** of the CodeAlpha internship.

## Features

- Lists the available stocks and their prices
- Accepts stock names in any letter case
- Rejects unknown stocks and invalid quantities
- Combines quantities when the same stock is entered more than once
- Prints a formatted portfolio summary
- Optionally saves the report to `portfolio.txt`

## Available Stocks

| Symbol | Price (USD) |
|--------|-------------|
| AAPL   | $180 |
| TSLA   | $250 |
| GOOGL  | $140 |
| MSFT   | $330 |
| AMZN   | $125 |

> Prices are hardcoded sample values, not live market data.

## Requirements

- Python 3.6 or later
- No external libraries

## Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. Run the script:

   ```bash
   python portfolio_tracker.py
   ```

3. Enter a stock name and quantity. Type `Done` when finished.

## Example Output

After adding 10 shares of AAPL and 5 shares of TSLA:

```text
=============================================
         STOCK PORTFOLIO SUMMARY
=============================================
Stock       Qty    Price        Value
---------------------------------------------
AAPL         10 $    180 $       1800
TSLA          5 $    250 $       1250
---------------------------------------------
Total Shares:             15
Total Investment:         $3050
=============================================
```

## Concepts Used

Dictionaries, functions, loops, input validation, string formatting and file handling.

## Possible Improvements

- Fetch live prices from a stock market API
- Export reports as CSV
- Allow removing or editing entries
