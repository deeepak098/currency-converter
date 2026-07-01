import streamlit as st
from converter import convert_currency

st.set_page_config(
    page_title="Currency Converter",
    page_icon="💱",
    layout="centered"
)

st.title("💱 Currency Converter")
st.write("Convert money from one currency to another.")

# List of currencies
currencies = [
    "USD",
    "INR",
    "EUR",
    "GBP",
    "JPY",
    "AUD",
    "CAD",
    "CHF"
]

# Amount
amount = st.number_input(
    "Enter Amount",
    min_value=0.0,
    value=1.0,
    step=1.0
)

# From Currency
from_currency = st.selectbox(
    "From Currency",
    currencies
)

# To Currency
to_currency = st.selectbox(
    "To Currency",
    currencies,
    index=1
)

# Convert Button
convert = st.button("Convert")

if convert:
    result = convert_currency(
        amount,
        from_currency,
        to_currency
    )

    st.success(
        f"{amount} {from_currency} = {result} {to_currency}"
    )