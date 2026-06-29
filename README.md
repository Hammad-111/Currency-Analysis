# Currency Analysis

This is a Python application that retrieves historical exchange rates for 15 currencies over a specified number of days, performs statistical analysis, and exports the results to CSV and PDF reports.

The application uses the free Exchange Rate API by Fawaz Ahmed, which does not require an API key or have usage limits:

https://github.com/fawazahmed0/exchange-api

## Features

For each currency, the application calculates:

* Minimum, maximum, and average exchange rate
* Volatility (standard deviation)
* Overall performance (percentage increase or decrease over the selected period)
* Average daily rate of change
* Short-term and long-term moving averages
* Latest available exchange rate

The application generates the following output files:

* `output/summary.csv` – Summary statistics for each currency
* `output/history.csv` – Historical daily exchange rate data
* `output/report.pdf` – A report highlighting the top 3 best-performing and bottom 3 worst-performing currencies, along with volatility and rate of change for all currencies

## Supported Currencies

The following currencies are analyzed against the selected base currency (default: USD):

* EUR
* GBP
* JPY
* AUD
* CAD
* CHF
* CNY
* INR
* PKR
* SAR
* AED
* TRY
* SEK
* NZD
* SGD

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

Run the application by specifying the number of historical days to analyze:

```bash
python main.py --days 30
```

Replace `30` with the desired number of days.

### Command-Line Options

* `-n`, `--days` – Number of historical days to analyze (required)
* `-b`, `--base` – Base currency (default: `usd`)
* `--short` – Short-term moving average window (default: `3`)
* `--long` – Long-term moving average window (default: `7`)
* `-o`, `--output` – Output directory (default: `output`)

Example:

```bash
python main.py --days 60 --base usd --short 5 --long 20
```

## Project Structure

```text
arg_parser.py   - Parses command-line arguments
api_client.py   - Fetches exchange rate data from the API
analysis.py     - Performs statistical calculations
report.py       - Generates CSV and PDF reports
main.py         - Application entry point
```
