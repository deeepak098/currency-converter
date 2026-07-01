import streamlit as st
from converter import convert_currency

# -------------------- PAGE CONFIG --------------------

st.set_page_config(
    page_title="Currency Converter",
    page_icon="💱",
    layout="centered"
)

# -------------------- CUSTOM CSS --------------------

st.markdown("""
<style>

html, body, [class*="css"]{
    font-family: Arial, sans-serif;
}

.main{
    background-color:#f4f7fb;
}

.title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#1E3A8A;
}

.subtitle{
    text-align:center;
    color:#6B7280;
    font-size:18px;
    margin-bottom:35px;
}

.result{
    background:#E8F5E9;
    padding:20px;
    border-radius:12px;
    text-align:center;
    font-size:28px;
    font-weight:bold;
    color:#1B5E20;
}

.rate{
    text-align:center;
    color:gray;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------

st.markdown(
    '<p class="title">💱 Currency Converter</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Live Exchange Rates • Fast • Accurate</p>',
    unsafe_allow_html=True
)

# -------------------- INPUTS --------------------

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

amount = st.number_input(
    "💵 Amount",
    min_value=0.0,
    value=1.0,
    step=1.0
)

col1, col2 = st.columns(2)

with col1:
    from_currency = st.selectbox(
        "🌍 From",
        currencies
    )

with col2:
    to_currency = st.selectbox(
        "🌎 To",
        currencies,
        index=1
    )

st.write("")

convert = st.button(
    "💱 Convert Currency",
    use_container_width=True
)

# -------------------- RESULT --------------------

if convert:

    with st.spinner("Fetching latest exchange rates..."):

        result = convert_currency(
            amount,
            from_currency,
            to_currency
        )

    st.divider()

    st.markdown(
        f"""
        <div class="result">
            {amount} {from_currency}<br><br>
            ⬇️<br><br>
            {result} {to_currency}
        </div>
        """,
        unsafe_allow_html=True
    )