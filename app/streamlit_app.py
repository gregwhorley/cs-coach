"""Owner Activation Coach — Streamlit POC.

Run locally:
    .venv/bin/streamlit run app/streamlit_app.py

API key resolution:
    1. st.secrets["ANTHROPIC_API_KEY"]   (Streamlit Cloud / .streamlit/secrets.toml)
    2. ANTHROPIC_API_KEY env var
    3. The user-supplied override in the sidebar
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import streamlit as st

# Make the local package importable when running `streamlit run app/...`
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from app.coach import list_demo_owners, run_coach  # noqa: E402

st.set_page_config(
    page_title="Evolve Owner Activation Coach",
    page_icon="🏠",
    layout="wide",
)


def resolve_api_key() -> str | None:
    try:
        key = st.secrets.get("ANTHROPIC_API_KEY")  # type: ignore[attr-defined]
        if key:
            return key
    except (FileNotFoundError, st.errors.StreamlitSecretNotFoundError):  # type: ignore[attr-defined]
        pass
    return os.environ.get("ANTHROPIC_API_KEY")


def render_sidebar() -> tuple[str, str | None]:
    st.sidebar.title("Owner Activation Coach")
    st.sidebar.caption(
        "Core tier, single-property owners. Pre-activation funnel only."
    )

    owners = list_demo_owners()
    options = {o["label"]: o["owner_id"] for o in owners}
    label = st.sidebar.selectbox(
        "Pick a demo owner",
        list(options.keys()),
        index=0,
    )
    owner_id = options[label]

    st.sidebar.divider()
    st.sidebar.subheader("API key")
    auto_key = resolve_api_key()
    if auto_key:
        st.sidebar.success("Using key from secrets/env")
        key_override = st.sidebar.text_input(
            "Override (optional)", type="password", value=""
        )
        api_key = key_override or auto_key
    else:
        st.sidebar.warning(
            "No ANTHROPIC_API_KEY found in secrets or env. Paste one to run the coach."
        )
        api_key = st.sidebar.text_input("Anthropic API key", type="password")

    st.sidebar.divider()
    st.sidebar.caption(
        "Model: claude-sonnet-4-6 · Prompt cached across turns "
        "(verify cache_read_input_tokens > 0 after the second run)."
    )

    return owner_id, api_key or None


def main() -> None:
    owner_id, api_key = render_sidebar()

    st.title("Owner Activation Coach")
    st.markdown(
        f"**Owner:** `{owner_id}` — ask the coach to diagnose what's blocking "
        "activation and produce a plan."
    )

    user_prompt = st.text_area(
        "Ask the coach",
        value=f"Diagnose owner {owner_id} and produce an activation plan.",
        height=80,
    )

    run = st.button("Generate plan", type="primary", disabled=not api_key)

    if not api_key:
        st.info(
            "Add your Anthropic API key in the sidebar to enable the **Generate plan** button."
        )
        return

    if not run:
        return

    trace_col, output_col = st.columns([1, 1])

    with trace_col:
        st.subheader("Live tool trace")
        trace_container = st.container()

    with output_col:
        st.subheader("Coach output")
        output_container = st.container()

    usage_running = {
        "input_tokens": 0,
        "output_tokens": 0,
        "cache_creation_input_tokens": 0,
        "cache_read_input_tokens": 0,
    }

    final_text: str | None = None

    with st.spinner("Coach is thinking..."):
        try:
            for event in run_coach(user_prompt, api_key=api_key):
                if event.kind == "tool_call":
                    with trace_container:
                        st.markdown(
                            f"**🔧 `{event.payload['name']}`**"
                        )
                        st.code(
                            json.dumps(event.payload["input"], indent=2),
                            language="json",
                        )
                elif event.kind == "tool_result":
                    with trace_container:
                        with st.expander(
                            f"✅ Result of `{event.payload['name']}`"
                        ):
                            try:
                                pretty = json.dumps(
                                    json.loads(event.payload["result"]),
                                    indent=2,
                                    default=str,
                                )
                            except (TypeError, ValueError):
                                pretty = event.payload["result"]
                            st.code(pretty, language="json")
                elif event.kind == "tool_error":
                    with trace_container:
                        st.error(
                            f"Tool **{event.payload['name']}** errored: "
                            f"{event.payload['error']}"
                        )
                elif event.kind == "usage":
                    for k, v in event.payload.items():
                        usage_running[k] = usage_running.get(k, 0) + int(v)
                elif event.kind == "final":
                    final_text = event.payload["text"]
        except Exception as exc:  # noqa: BLE001 - surface to user
            st.error(f"Coach failed: {type(exc).__name__}: {exc}")
            return

    if final_text:
        with output_container:
            st.markdown(final_text)

    st.divider()
    cols = st.columns(4)
    cols[0].metric("Input tokens", usage_running["input_tokens"])
    cols[1].metric("Output tokens", usage_running["output_tokens"])
    cols[2].metric(
        "Cache writes", usage_running["cache_creation_input_tokens"]
    )
    cols[3].metric(
        "Cache reads", usage_running["cache_read_input_tokens"]
    )
    if usage_running["cache_read_input_tokens"] == 0:
        st.caption(
            "Cache reads are 0. If this stays 0 across runs, the cached "
            "prefix is below Sonnet 4.6's 2048-token minimum — bulk up the "
            "system prompt or tool descriptions."
        )


if __name__ == "__main__":
    main()
