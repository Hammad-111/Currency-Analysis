import csv

from fpdf import FPDF

columns = [
    "currency", "latest", "min", "max", "average",
    "volatility", "performance", "rate_of_change",
    "short_ma", "long_ma",
]

headers = [
    "Currency", "Latest", "Min", "Max", "Average",
    "Volatility", "Performance %", "Rate of Change",
    "Short MA", "Long MA",
]


def format_value(value):
    if isinstance(value, float):
        return f"{value:.4f}"
    return str(value)


def write_summary_csv(rows, path):
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        for row in rows:
            writer.writerow([format_value(row[column]) for column in columns])


def write_history_csv(dates, prices, path):
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["date"] + [code.upper() for code in prices])
        for index, day in enumerate(dates):
            line = [day] + [format_value(prices[code][index]) for code in prices]
            writer.writerow(line)


def write_pdf(rows, base, days, path):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, "Currency Analysis Report", ln=True, align="C")
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 8, f"Base: {base.upper()}  |  Last {days} days", ln=True, align="C")
    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, "Top 3 Best", ln=True)
    pdf.set_font("Helvetica", "", 11)
    for row in rows[:3]:
        pdf.cell(0, 7, f"  {row['currency']}: {row['performance']:.2f}%", ln=True)

    pdf.ln(2)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, "Bottom 3 Worst", ln=True)
    pdf.set_font("Helvetica", "", 11)
    for row in rows[-3:]:
        pdf.cell(0, 7, f"  {row['currency']}: {row['performance']:.2f}%", ln=True)

    pdf.ln(4)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, "Volatility & Rate of Change", ln=True)
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(40, 8, "Currency", border=1)
    pdf.cell(50, 8, "Volatility", border=1)
    pdf.cell(50, 8, "Rate of Change", border=1, ln=True)
    pdf.set_font("Helvetica", "", 10)
    for row in rows:
        pdf.cell(40, 8, row["currency"], border=1)
        pdf.cell(50, 8, f"{row['volatility']:.4f}", border=1)
        pdf.cell(50, 8, f"{row['rate_of_change']:.4f}", border=1, ln=True)

    pdf.output(path)
