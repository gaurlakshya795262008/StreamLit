"""Real-time currency converter built with Streamlit and FreeCurrencyAPI."""

from __future__ import annotations

import os
from dataclasses import dataclass
import requests
import streamlit as st

APP_TITLE = "Currency Converter"
API_BASE_URL = "https://api.freecurrencyapi.com/v1/latest"
DEFAULT_API_KEY = "fca_live_GitwUO8JDyfnLjxmTCJRR69gEef6OPogN5YRFIqI"
BASE_CURRENCIES: list[str] = ["USD", "EUR", "GBP", "JPY", "AUD", "CAD", "INR"]
TARGET_CURRENCIES: list[str] = ["USD", "AED", "JPY", "GBP", "EUR"]
REQUEST_TIMEOUT_SECONDS = 10


@dataclass(frozen=True)
class ConversionResult:
    """Represent a completed currency conversion."""

    amount: float
    base_currency: str
    target_currency: str
    rate: float
    converted_amount: float


def configure_page() -> None:
    """Configure page metadata and layout."""
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="💱",
        layout="centered",
    )


def get_api_key() -> str:
    """Resolve API key from Streamlit secrets, environment variable, or fallback."""
    try:
        secret_key = st.secrets.get("FREECURRENCY_API_KEY", "")
    except Exception:
        secret_key = ""

    return (
        str(secret_key).strip()
        or os.getenv("FREECURRENCY_API_KEY", "").strip()
        or DEFAULT_API_KEY
    )


@st.cache_data(ttl=300, show_spinner="Fetching live exchange rates...")
def fetch_exchange_rate(
    api_key: str,
    base_currency: str,
    target_currency: str,
) -> float | None:
    """Fetch exchange rate from FreeCurrencyAPI with error handling."""
    if not api_key:
        return None

    params = {
        "apikey": api_key,
        "base_currency": base_currency,
        "currencies": target_currency,
    }

    try:
        response = requests.get(
            url=API_BASE_URL,
            params=params,
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
        payload = response.json()
        rate = payload.get("data", {}).get(target_currency)
        if rate is None:
            return None
        return float(rate)
    except (requests.RequestException, ValueError, TypeError):
        return None


def render_converter_inputs() -> tuple[float, str, str]:
    """Render amount and currency selection controls."""
    amount = st.number_input(
        label="Enter amount:",
        min_value=1.0,
        value=100.0,
        step=1.0,
        format="%.2f",
    )

    col1, col2 = st.columns(2)
    with col1:
        base_currency = st.selectbox(
            label="Base Currency:",
            options=BASE_CURRENCIES,
            index=0,
        )
    with col2:
        default_target_index = (
            TARGET_CURRENCIES.index("EUR") if "EUR" in TARGET_CURRENCIES else 0
        )
        target_currency = st.selectbox(
            label="Target Currency:",
            options=TARGET_CURRENCIES,
            index=default_target_index,
        )

    return float(amount), base_currency, target_currency


def render_result(result: ConversionResult) -> None:
    """Display conversion metrics and formatted summary."""
    st.success("Currency data fetched successfully!")

    col1, col2 = st.columns(2)
    col1.metric(
        label=f"Converted ({result.target_currency})",
        value=f"{result.converted_amount:,.2f}",
    )
    col2.metric(
        label=f"Exchange Rate (1 {result.base_currency})",
        value=f"{result.rate:,.4f} {result.target_currency}",
    )


def main() -> None:
    """Run the Streamlit currency converter application."""
    configure_page()
    st.title(APP_TITLE)
    st.caption("Convert amounts using live exchange rates.")

    amount, base_currency, target_currency = render_converter_inputs()
    api_key = get_api_key()

    if st.button("Convert", type="primary", use_container_width=True):
        if base_currency == target_currency:
            st.info(
                f"Both currencies are **{base_currency}**. "
                f"Converted amount: **{amount:,.2f} {target_currency}**."
            )
            return

        rate = fetch_exchange_rate(
            api_key=api_key,
            base_currency=base_currency,
            target_currency=target_currency,
        )

        if rate is None:
            st.error("Failed to fetch conversion rate. Check your connection or API key.")
            return

        converted_amount = amount * rate
        render_result(
            ConversionResult(
                amount=amount,
                base_currency=base_currency,
                target_currency=target_currency,
                rate=rate,
                converted_amount=converted_amount,
            )
        )


if __name__ == "__main__":
    main()