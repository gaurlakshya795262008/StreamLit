"""Streamlit layout showcase featuring columns, sidebar controls, and markdown."""

from __future__ import annotations

from dataclasses import dataclass
from io import BytesIO
from urllib.request import Request, urlopen
from PIL import Image
import streamlit as st

APP_TITLE = "Streamlit Layout & UI Showcase"
CLOUD_PROVIDERS: list[str] = [
    "AWS Cloud",
    "Microsoft Azure",
    "Google Cloud",
]

# IMPORTANT: Keep these as plain strings ONLY (no [url](url) markdown syntax)
MOUNTAIN_PHOTO_URL = (
    "https://images.unsplash.com/photo-1506744038136-46273834b3fb"
    "?w=800&auto=format&fit=crop&q=80"
)
SKILL_BANNER_URL = (
    "https://images.unsplash.com/photo-1791796478916-efd6e46cee24"
    "?w=600&auto=format&fit=crop&q=80"
)
GUIDELINES: list[str] = [
    "Keep late-night work balanced so focus stays sharp.",
    "Stay properly hydrated throughout coding sessions.",
    "Use focus music or ambient audio only when it helps concentration.",
]


@dataclass(frozen=True)
class SidebarState:
    """Store values captured from the sidebar controls."""

    user_name: str
    cloud_provider: str


def configure_page() -> None:
    """Configure page title, icon, and layout."""
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🧩",
        layout="wide",
    )


@st.cache_data(show_spinner=False)
def load_remote_image(url: str) -> Image.Image | None:
    """Download an image safely and return a PIL Image, or None on failure."""
    clean_url = url.strip()
    if not clean_url.startswith(("http://", "https://")):
        return None

    try:
        request = Request(
            clean_url,
            headers={"User-Agent": "Mozilla/5.0"},
        )
        with urlopen(request, timeout=8) as response:
            image_bytes = response.read()
        return Image.open(BytesIO(image_bytes))
    except Exception:
        return None


def render_image_safe(url: str, caption: str, width: int) -> None:
    """Render an image cleanly without crashing the app if download fails."""
    image = load_remote_image(url)
    if image is not None:
        st.image(
            image=image,
            caption=caption,
            width=width,
        )
    else:
        st.warning(f"Image preview unavailable right now ({caption}).")


def render_sidebar() -> SidebarState:
    """Render sidebar inputs and preview image."""
    with st.sidebar:
        st.header("Workspace Controls")
        user_name = st.text_input("Enter your name:").strip()
        cloud_provider = st.selectbox(
            label="Which server are you using?",
            options=CLOUD_PROVIDERS,
            index=0,
        )
        st.divider()
        render_image_safe(
            url=SKILL_BANNER_URL,
            caption="Workspace Preview",
            width=260,
        )

    return SidebarState(
        user_name=user_name,
        cloud_provider=cloud_provider,
    )


def render_two_column_cards(sidebar_state: SidebarState) -> None:
    """Render two interactive columns for profile and skills."""
    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.subheader("Name")
        st.write(
            f"Active User: **{sidebar_state.user_name}**"
            if sidebar_state.user_name
            else "Active User: *Not provided yet*"
        )
        if st.button("Show Profile Image", key="btn_name_img"):
            render_image_safe(
                url=MOUNTAIN_PHOTO_URL,
                caption="Mountain Sunset",
                width=220,
            )

    with col2:
        st.subheader("Skill")
        st.write(f"Selected Cloud: **{sidebar_state.cloud_provider}**")
        if st.button("Show Skill Image", key="btn_skill_img"):
            render_image_safe(
                url=SKILL_BANNER_URL,
                caption="Skill Visual",
                width=220,
            )


def render_notes_and_snippet() -> None:
    """Render guidelines expander and Agentic AI markdown block."""
    with st.expander("Instructions to Follow", expanded=False):
        for index, item in enumerate(GUIDELINES, start=1):
            st.write(f"{index}. {item}")

    st.divider()
    st.markdown("### Agentic AI")
    st.markdown("> This is the AI series!")
    st.code('print("Hello World!")', language="python")


def main() -> None:
    """Run the Streamlit layout showcase app."""
    configure_page()
    sidebar_state = render_sidebar()

    st.title(APP_TITLE)
    render_two_column_cards(sidebar_state)
    st.divider()
    render_notes_and_snippet()


if __name__ == "__main__":
    main()