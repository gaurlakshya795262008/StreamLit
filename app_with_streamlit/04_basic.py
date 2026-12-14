"""Interactive CSV explorer and city filter built with Streamlit and pandas."""

from __future__ import annotations

import pandas as pd
import streamlit as st
from streamlit.runtime.uploaded_file_manager import UploadedFile

APP_TITLE = "CSV Practice in Streamlit"
CITY_COLUMN = "City"


def configure_page() -> None:
    """Configure Streamlit page title, icon, and layout."""
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="📊",
        layout="wide",
    )


@st.cache_data(show_spinner="Reading CSV file...")
def load_csv_data(file_bytes: bytes) -> pd.DataFrame:
    """Parse raw CSV bytes into a pandas DataFrame."""
    from io import BytesIO

    return pd.read_csv(BytesIO(file_bytes))


def render_data_overview(df: pd.DataFrame) -> None:
    """Display row/column metrics, data preview, and summary statistics."""
    col1, col2, col3 = st.columns(3)
    col1.metric("Rows", f"{len(df):,}")
    col2.metric("Columns", f"{len(df.columns):,}")
    col3.metric("Missing Cells", f"{int(df.isna().sum().sum()):,}")

    st.subheader("Data Preview")
    st.dataframe(df, use_container_width=True)

    st.subheader("Summary Statistics")
    numeric_df = df.select_dtypes(include="number")
    if not numeric_df.empty:
        st.dataframe(df.describe(), use_container_width=True)
    else:
        st.info("No numeric columns found for statistical summary.")


def render_city_filter(df: pd.DataFrame) -> None:
    """Filter DataFrame rows by a selected city column value."""
    st.subheader("Filter by City")

    if CITY_COLUMN not in df.columns:
        st.warning(
            f"Column '{CITY_COLUMN}' was not found in this CSV. "
            f"Available columns: {', '.join(map(str, df.columns))}"
        )
        return

    cities = sorted(df[CITY_COLUMN].dropna().astype(str).unique().tolist())
    if not cities:
        st.info(f"No valid values found in '{CITY_COLUMN}'.")
        return

    selected_city = st.selectbox(
        label="Select a city:",
        options=cities,
        index=0,
    )
    filtered_df = df[df[CITY_COLUMN].astype(str) == selected_city]

    st.caption(f"Showing {len(filtered_df):,} matching row(s) for **{selected_city}**.")
    st.dataframe(filtered_df, use_container_width=True)


def main() -> None:
    """Run the CSV practice Streamlit application."""
    configure_page()
    st.title(APP_TITLE)

    uploaded_file: UploadedFile | None = st.file_uploader(
        label="Upload your CSV file:",
        type=["csv"],
    )

    if uploaded_file is None:
        st.info("Upload a CSV file above to inspect data, statistics, and city filters.")
        return

    try:
        df = load_csv_data(uploaded_file.getvalue())
    except Exception as exc:
        st.error(f"Could not read the CSV file: {exc}")
        return

    if df.empty:
        st.warning("The uploaded CSV file is empty.")
        return

    render_data_overview(df)
    st.divider()
    render_city_filter(df)


if __name__ == "__main__":
    main()