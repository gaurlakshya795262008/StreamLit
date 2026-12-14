"""Streamlit practice application for building AI application frontends."""

from __future__ import annotations

import streamlit as st

APP_TITLE = "Streamlit Practice"
APP_SUBTITLE = "Working over AI Applications"
APP_DESCRIPTION = (
    "Streamlit helps build fast, interactive frontends for AI and data applications."
)
PROGRAMMING_LANGUAGES: list[str] = [
    "Python",
    "Java",
    "C",
    "JavaScript",
    "Nothing",
]


def configure_page() -> None:
    """Set page metadata and layout configuration."""
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="⚡",
        layout="centered",
    )


def render_header() -> None:
    """Render application header and overview copy."""
    st.title(APP_TITLE)
    st.subheader(APP_SUBTITLE)
    st.write(APP_DESCRIPTION)
    st.divider()


def render_language_selector(languages: list[str]) -> str:
    """Render a language selector and return the user's choice."""
    return st.selectbox(
        label="Pick your favourite programming language:",
        options=languages,
        index=0,
    )


def main() -> None:
    """Run the Streamlit application."""
    configure_page()
    render_header()

    selected_language = render_language_selector(PROGRAMMING_LANGUAGES)
    st.info(f"You chose: **{selected_language}**")

    if st.button("Send Selection", type="primary"):
        st.session_state["last_submitted_language"] = selected_language
        st.success(f"Request sent successfully for **{selected_language}**!")


if __name__ == "__main__":
    main()