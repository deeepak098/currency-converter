import requests


def convert_currency(amount, from_currency, to_currency):

    url = f"https://open.er-api.com/v6/latest/{from_currency}"

    response = requests.get(url)

    data = response.json()

    rate = data["rates"][to_currency]

    converted_amount = amount * rate

    return round(converted_amount, 2)