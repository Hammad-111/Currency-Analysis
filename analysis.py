import statistics

currencies = [
    "eur", "gbp", "jpy", "aud", "cad",
    "chf", "cny", "inr", "pkr", "sar",
    "aed", "try", "sek", "nzd", "sgd",
]


def build_series(daily_data):
    dates = []
    prices = {code: [] for code in currencies}
    for day, rates in daily_data:
        dates.append(day)
        for code in currencies:
            rate = rates.get(code)
            if rate is None and prices[code]:
                rate = prices[code][-1]
            prices[code].append(rate)
    return dates, prices


def moving_average(prices, window):
    window = min(window, len(prices))
    return sum(prices[-window:]) / window


def percent_change(prices):
    first = prices[0]
    last = prices[-1]
    if first == 0:
        return 0.0
    return (last - first) / first * 100


def analyse(prices_by_code, days, short_window, long_window, latest_rates):
    summary = {}
    for code, prices in prices_by_code.items():
        if not prices:
            continue
        change = percent_change(prices)
        summary[code] = {
            "currency": code.upper(),
            "latest": latest_rates.get(code) if latest_rates else prices[-1],
            "min": min(prices),
            "max": max(prices),
            "average": statistics.mean(prices),
            "volatility": statistics.pstdev(prices),
            "performance": change,
            "rate_of_change": change / days,
            "short_ma": moving_average(prices, short_window),
            "long_ma": moving_average(prices, long_window),
        }
    return summary


def rank_by_performance(summary):
    rows = list(summary.values())
    rows.sort(key=lambda row: row["performance"], reverse=True)
    return rows
