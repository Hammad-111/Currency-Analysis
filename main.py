import os

import analysis
import api_client
from arg_parser import ArgParser
from report import write_history_csv, write_pdf, write_summary_csv


def main():
    args = ArgParser().parse()

    print(f"Fetching last {args.days} days (base: {args.base.upper()})...")
    daily_data = []
    for day, rates in api_client.history(args.base, args.days):
        daily_data.append((day, rates))
        print("  got", day)

    if len(daily_data) < 2:
        print("Not enough data, try again later.")
        return

    print("Fetching latest...")
    latest_rates = api_client.latest(args.base) or {}

    dates, prices = analysis.build_series(daily_data)
    summary = analysis.analyse(prices, args.days, args.short, args.long, latest_rates)
    rows = analysis.rank_by_performance(summary)

    os.makedirs(args.output, exist_ok=True)
    summary_path = os.path.join(args.output, "summary.csv")
    history_path = os.path.join(args.output, "history.csv")
    pdf_path = os.path.join(args.output, "report.pdf")

    write_summary_csv(rows, summary_path)
    write_history_csv(dates, prices, history_path)
    write_pdf(rows, args.base, args.days, pdf_path)

if __name__ == "__main__":
    main()
