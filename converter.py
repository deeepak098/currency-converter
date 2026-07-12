import requests


def get_exchange_rate(from_currency, to_currency):
    url = f"https://open.er-api.com/v6/latest/{from_currency}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as exc:
        raise RuntimeError("Unable to fetch exchange rates right now.") from exc
    except ValueError as exc:
        raise RuntimeError("The exchange rate service returned an invalid response.") from exc

    if data.get("result") == "error":
        raise RuntimeError("The exchange rate service could not process this currency.")

    try:
        return data["rates"][to_currency]
    except KeyError as exc:
        raise RuntimeError("This currency pair is not available right now.") from exc


def convert_currency(amount, from_currency, to_currency):
    rate = get_exchange_rate(from_currency, to_currency)

    converted_amount = amount * rate

    return round(converted_amount, 2)
