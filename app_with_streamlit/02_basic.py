"""Interactive Streamlit playground for model parameters and cloud settings."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
import streamlit as st

APP_TITLE = "This is Something New!"
CLOUD_PROVIDERS: list[str] = [
    "AWS Cloud",
    "Microsoft Azure",
    "Google Cloud",
]


@dataclass(frozen=True)
class PlaygroundConfig:
    """Hold user-selected parameters from the Streamlit UI."""

    server_enabled: bool
    server_provider: str
    model_temperature: int
    input_value: int
    user_name: str
    dob: date


def configure_page() -> None:
    """Configure Streamlit page metadata and layout."""
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🛠️",
        layout="centered",
    )


def render_server_controls() -> tuple[bool, str]:
    """Render server toggle and cloud provider selection."""
    st.subheader("Server & Cloud Settings")
    server_enabled = st.checkbox("On the server", value=False)

    if server_enabled:
        st.info("Server is On")

    server_provider = st.radio(
        label="Which server are you using?",
        options=CLOUD_PROVIDERS,
        index=0,
    )
    return server_enabled, server_provider


def render_model_controls() -> tuple[int, int]:
    """Render numeric model temperature and input controls."""
    st.subheader("Model & Input Parameters")
    model_temperature = st.slider(
        label="Model Temperature",
        min_value=1,
        max_value=500,
        value=10,
    )
    input_value = st.number_input(
        label="Enter your input value:",
        min_value=0,
        max_value=250,
        value=0,
        step=1,
    )
    return model_temperature, int(input_value)


def render_user_profile() -> tuple[str, date]:
    """Render user identity inputs and return name and date of birth."""
    st.subheader("User Details")
    user_name = st.text_input("Enter your name:").strip()

    if user_name:
        st.write(f"Hello **{user_name}**, this is something crazy you ever found here!")
    else:
        st.caption("Enter your name to personalize your greeting.")

    dob = st.date_input("Enter DOB:", value=date(2005, 1, 1))
    return user_name, dob


def main() -> None:
    """Run the Streamlit playground app."""
    configure_page()
    st.title(APP_TITLE)

    if st.button("Submit", type="primary"):
        st.success("Request sent to the backend!")

    st.divider()
    server_enabled, server_provider = render_server_controls()

    st.divider()
    model_temperature, input_value = render_model_controls()

    st.divider()
    user_name, dob = render_user_profile()

    config = PlaygroundConfig(
        server_enabled=server_enabled,
        server_provider=server_provider,
        model_temperature=model_temperature,
        input_value=input_value,
        user_name=user_name,
        dob=dob,
    )

    with st.expander("Current Configuration Payload", expanded=False):
        st.json(
            {
                "server_enabled": config.server_enabled,
                "server_provider": config.server_provider,
                "model_temperature": config.model_temperature,
                "input_value": config.input_value,
                "user_name": config.user_name or None,
                "dob": config.dob.isoformat(),
            }
        )


if __name__ == "__main__":
    main()