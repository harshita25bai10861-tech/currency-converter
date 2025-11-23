import streamlit as st
import pandas as pd

st.set_page_config(page_title="Currency Converter", layout="centered")

st.title("💱 Simple Currency Converter")

st.write(
    "This is a 100% Python + Streamlit based currency converter. "
    "It uses example offline rates stored in the code so that it can run without internet."
)

# Example rates relative to a base currency (INR in this case).
# Values are example rates and can be adjusted.
RATES_IN_INR = {
    "INR": 1.0,     # Indian Rupee
    "USD": 83.0,    # US Dollar
    "EUR": 89.0,    # Euro
    "GBP": 103.0,   # British Pound
    "JPY": 0.55,    # Japanese Yen
    "AED": 22.5,    # UAE Dirham
}


def convert_currency(amount: float, from_curr: str, to_curr: str) -> float:
    """
    Convert 'amount' from 'from_curr' to 'to_curr' using RATES_IN_INR.
    Logic: amount_in_inr = amount * rate_of_from
           result = amount_in_inr / rate_of_to
    """
    if from_curr not in RATES_IN_INR or to_curr not in RATES_IN_INR:
        raise ValueError("Unsupported currency selected.")

    amount_in_inr = amount * RATES_IN_INR[from_curr]
    result = amount_in_inr / RATES_IN_INR[to_curr]
    return result


st.sidebar.header("Settings")
show_rate_table = st.sidebar.checkbox("Show reference rate table", value=True)

st.subheader("Convert")

col1, col2 = st.columns(2)
with col1:
    from_currency = st.selectbox("From currency", list(RATES_IN_INR.keys()))
with col2:
    to_currency = st.selectbox("To currency", list(RATES_IN_INR.keys()), index=1)

amount = st.number_input("Amount to convert", min_value=0.0, value=1.0, step=1.0)

if st.button("Convert"):
    if amount < 0:
        st.error("Amount cannot be negative.")
    elif from_currency == to_currency:
        st.info("Source and target currencies are the same. Result is the same amount.")
        st.success(f"{amount:.2f} {from_currency} = {amount:.2f} {to_currency}")
    else:
        result = convert_currency(amount, from_currency, to_currency)
        st.success(f"{amount:.2f} {from_currency} = {result:.4f} {to_currency}")

st.markdown("---")
st.subheader("About this project")
st.write(
    "- Built using Python and Streamlit.\n"
    "- Uses a simple dictionary of example currency rates relative to INR.\n"
    "- Designed for learning and demonstration as part of a course project.\n"
    "- Rates can be updated easily in the RATES_IN_INR dictionary inside the code."
)

if show_rate_table:
    st.markdown("### Reference Rate Table (relative to INR)")
    df = pd.DataFrame(
        [
            {"Currency": curr, "Example value in INR (1 unit)": rate}
            for curr, rate in RATES_IN_INR.items()
        ]
    )
    st.table(df)
