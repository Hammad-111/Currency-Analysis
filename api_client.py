from datetime import date, timedelta

import requests

api_url = "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@{day}/v1/currencies/{base}.min.json"


def get_rates(day, base):
    try:
        response = requests.get(api_url.format(day=day, base=base), timeout=20)
        if response.status_code == 200:
            return response.json().get(base)
    except requests.RequestException:
        return None
    return None


def history(base, days):
    today = date.today()
    for back in range(days, 0, -1):
        day = (today - timedelta(days=back)).isoformat()
        rates = get_rates(day, base)
        if rates:
            yield day, rates


def latest(base):
    return get_rates("latest", base)
