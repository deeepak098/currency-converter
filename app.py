import streamlit as st
from converter import get_exchange_rate

# -------------------- PAGE CONFIG --------------------

st.set_page_config(
    page_title="Currency Converter",
    page_icon="💱",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# -------------------- CUSTOM CSS --------------------

st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 15% 10%, rgba(45, 212, 191, 0.18), transparent 28%),
        radial-gradient(circle at 85% 0%, rgba(251, 191, 36, 0.16), transparent 30%),
        linear-gradient(135deg, #f8fafc 0%, #eef2ff 48%, #ecfeff 100%);
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 860px;
    padding-top: 36px;
    padding-bottom: 48px;
}

.st-key-app_shell {
    background: rgba(255, 255, 255, 0.88);
    border: 1px solid rgba(148, 163, 184, 0.3);
    border-radius: 8px;
    box-shadow: 0 24px 80px rgba(15, 23, 42, 0.12);
    padding: 30px;
}

.cc-eyebrow {
    color: #0f766e !important;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 0;
    margin-bottom: 8px;
    text-transform: uppercase;
}

.cc-title {
    color: #0f172a !important;
    font-size: clamp(34px, 7vw, 58px);
    font-weight: 850;
    letter-spacing: 0;
    line-height: 1.02;
    margin: 0 0 12px;
}

.cc-subtitle {
    color: #475569 !important;
    font-size: 17px;
    line-height: 1.6;
    margin: 0 0 24px;
    max-width: 640px;
}

.st-key-converter_panel {
    background: #ffffff;
    border: 1px solid #dbe3ef;
    border-radius: 8px;
    padding: 24px;
    box-shadow: 0 14px 36px rgba(15, 23, 42, 0.08);
}

.cc-result-panel {
    background: linear-gradient(135deg, #0f172a 0%, #115e59 100%);
    border-radius: 8px;
    color: #ffffff;
    margin-top: 22px;
    padding: 26px;
}

.cc-result-label {
    color: rgba(255, 255, 255, 0.72);
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 0;
    margin-bottom: 10px;
    text-transform: uppercase;
}

.cc-result-value {
    font-size: clamp(30px, 7vw, 52px);
    font-weight: 850;
    line-height: 1.08;
    margin-bottom: 14px;
}

.cc-result-meta {
    color: rgba(255, 255, 255, 0.78);
    font-size: 15px;
    line-height: 1.6;
}

.cc-quick-grid {
    display: grid;
    gap: 12px;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    margin-top: 18px;
}

.cc-quick-card {
    background: rgba(248, 250, 252, 0.88);
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 14px;
}

.cc-quick-label {
    color: #64748b;
    font-size: 12px;
    font-weight: 750;
    margin-bottom: 5px;
}

.cc-quick-value {
    color: #0f172a;
    font-size: 18px;
    font-weight: 850;
}

div[data-testid="stNumberInput"] input,
div[data-baseweb="select"] > div {
    border-radius: 8px;
}

.stButton > button {
    background: #0f172a;
    border: 0;
    border-radius: 8px;
    color: #ffffff;
    font-size: 16px;
    font-weight: 800;
    min-height: 48px;
}

.stButton > button:hover {
    background: #115e59;
    border: 0;
    color: #ffffff;
}

@media (max-width: 640px) {
    .block-container {
        padding-left: 16px;
        padding-right: 16px;
    }

    .st-key-app_shell,
    .st-key-converter_panel {
        padding: 18px;
    }

    .cc-quick-grid {
        grid-template-columns: 1fr;
    }
}

</style>
""", unsafe_allow_html=True)

# -------------------- INPUTS --------------------

CURRENCY_LABELS = {
    "USD": "USD - United States Dollar",
    "INR": "INR - Indian Rupee",
    "EUR": "EUR - Euro",
    "GBP": "GBP - British Pound",
    "JPY": "JPY - Japanese Yen",
    "AUD": "AUD - Australian Dollar",
    "CAD": "CAD - Canadian Dollar",
    "CHF": "CHF - Swiss Franc",
}

currencies = list(CURRENCY_LABELS.keys())

with st.container(key="app_shell"):
    st.markdown(
        """
        <div class="cc-eyebrow">Live market converter</div>
        <h1 class="cc-title">Currency Converter</h1>
        <p class="cc-subtitle">
            Convert between major currencies with a clean, focused workspace and current exchange rates.
        </p>
        """,
        unsafe_allow_html=True,
    )

with st.container(key="converter_panel"):
    amount = st.number_input(
        "Amount",
        min_value=0.0,
        value=1.0,
        step=1.0,
        format="%.2f",
    )

    col1, col2 = st.columns(2)

    with col1:
        from_currency = st.selectbox(
            "From",
            currencies,
            format_func=lambda code: CURRENCY_LABELS[code],
        )

    with col2:
        to_currency = st.selectbox(
            "To",
            currencies,
            index=1,
            format_func=lambda code: CURRENCY_LABELS[code],
        )

    convert = st.button(
        "Convert Currency",
        use_container_width=True,
    )

# -------------------- RESULT --------------------

if convert:
    with st.spinner("Fetching latest exchange rates..."):
        try:
            rate = get_exchange_rate(from_currency, to_currency)
            result = round(amount * rate, 2)
        except RuntimeError as exc:
            st.error(str(exc))
        else:
            st.markdown(
                f"""
                <section class="cc-result-panel">
                    <div class="cc-result-label">Converted amount</div>
                    <div class="cc-result-value">{result:,.2f} {to_currency}</div>
                    <div class="cc-result-meta">
                        {amount:,.2f} {from_currency} at 1 {from_currency} = {rate:,.4f} {to_currency}
                    </div>
                </section>
                """,
                unsafe_allow_html=True,
            )

            st.markdown(
                f"""
                <div class="cc-quick-grid">
                    <div class="cc-quick-card">
                        <div class="cc-quick-label">From</div>
                        <div class="cc-quick-value">{from_currency}</div>
                    </div>
                    <div class="cc-quick-card">
                        <div class="cc-quick-label">To</div>
                        <div class="cc-quick-value">{to_currency}</div>
                    </div>
                    <div class="cc-quick-card">
                        <div class="cc-quick-label">Rate</div>
                        <div class="cc-quick-value">{rate:,.4f}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
