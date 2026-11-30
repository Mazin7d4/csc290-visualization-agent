
"""
CSC 290 - Visualization Authoring Prototype

Streamlit interface for state-driven visualization
editing using structured actions.
"""

import hashlib
import json

import pandas as pd
import streamlit as st

from src.agent import plan_actions, AgentError
from src.state import ChartState
from src.actions import apply_actions, InvalidAction
from src.visualization import (
    build_chart,
    VisualizationError,
)


st.set_page_config(
    page_title="CSC 290 Visualization Agent",
    layout="wide",
)

st.title(
    "LLM-Based Agent for Multi-Step Visualization Authoring"
)
st.caption("Research Prototype - CSC 290")


# --------------------------------------------------
# Dataset loading
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload a CSV dataset",
    type=["csv"],
)

if uploaded_file is None:
    st.info("Upload a CSV file to begin.")
    st.stop()

file_bytes = uploaded_file.getvalue()
dataset_id = hashlib.sha256(file_bytes).hexdigest()

try:
    df = pd.read_csv(uploaded_file)
except Exception as exc:
    st.error(f"Unable to read dataset: {exc}")
    st.stop()

if df.empty:
    st.warning("The dataset is empty.")
    st.stop()

if not df.columns.is_unique:
    st.error("The dataset contains duplicate column names.")
    st.stop()

columns = df.columns.tolist()
numeric_columns = df.select_dtypes(
    include="number"
).columns.tolist()

if not numeric_columns:
    st.error("The dataset needs a numeric column.")
    st.stop()

st.subheader("Dataset Preview")
st.dataframe(df.head(10), use_container_width=True)


# --------------------------------------------------
# Visualization state
# --------------------------------------------------

def initial_state():
    x_field = (
        "Month" if "Month" in columns else columns[0]
    )

    y_field = (
        "Revenue"
        if "Revenue" in numeric_columns
        else numeric_columns[0]
    )

    return ChartState(
        chart_type="bar",
        x_field=x_field,
        y_field=y_field,
        title="Dataset Visualization",
        color="blue",
    )


# Reset state whenever a different dataset is loaded.
if st.session_state.get("dataset_id") != dataset_id:
    st.session_state["dataset_id"] = dataset_id
    st.session_state["chart_state"] = initial_state()


# --------------------------------------------------
# Structured editing actions
# --------------------------------------------------

st.subheader("Visualization Editing")

st.write(
    "Apply structured editing actions to the "
    "current visualization."
)

example_actions = [
    {"action": "set_chart_type", "value": "line"},
    {"action": "set_color", "value": "green"},
    {
        "action": "set_title",
        "value": "Monthly Revenue Growth",
    },
]

with st.form("action_form"):

    action_text = st.text_area(
        "Editing Actions (JSON)",
        value=json.dumps(example_actions, indent=2),
        height=200,
    )

    submitted = st.form_submit_button(
        "Apply Actions",
        type="primary",
    )

if submitted:
    try:
        actions = json.loads(action_text)

        candidate = apply_actions(
            st.session_state["chart_state"],
            actions,
            columns,
        )

        # Validate the entire candidate before saving.
        build_chart(df, candidate)

        st.session_state["chart_state"] = candidate

        st.success("Actions applied successfully.")

    except (
        json.JSONDecodeError,
        InvalidAction,
        VisualizationError,
    ) as exc:
        st.error(f"Unable to apply actions: {exc}")



# --------------------------------------------------
# AI-powered natural-language editing
# --------------------------------------------------

st.subheader("AI Visualization Assistant")

with st.form("ai_form"):
    instruction = st.text_input(
        "Describe how you want to edit the chart",
        placeholder="Make this a green line chart"
    )

    generate = st.form_submit_button(
        "Generate with AI",
        type="primary"
    )

if generate:
    try:
        actions = plan_actions(
            instruction,
            st.session_state["chart_state"],
            columns
        )

        updated = apply_actions(
            st.session_state["chart_state"],
            actions,
            columns
        )

        # Validate before committing changes.
        build_chart(df, updated)

        st.session_state["chart_state"] = updated
        st.session_state["last_ai_actions"] = actions

        st.success("AI successfully updated the chart!")

    except (AgentError, InvalidAction, VisualizationError) as exc:
        st.error(str(exc))


if "last_ai_actions" in st.session_state:
    with st.expander("AI Generated Actions"):
        st.json(st.session_state["last_ai_actions"])


if st.button("Reset Visualization"):
    st.session_state["chart_state"] = initial_state()


# --------------------------------------------------
# Render current visualization
# --------------------------------------------------

state = st.session_state["chart_state"]

st.subheader("Current Visualization")

try:
    chart = build_chart(df, state)
    st.altair_chart(chart, use_container_width=True)

    with st.expander("Current Chart Configuration"):
        st.json(state.get_config())

    with st.expander("Editing History"):
        history = state.get_history()

        if history:
            st.dataframe(
                pd.DataFrame(history),
                use_container_width=True,
            )
        else:
            st.info("No editing actions recorded yet.")

    with st.expander("Vega-Lite Specification"):
        st.json(chart.to_dict())

except VisualizationError as exc:
    st.error(f"Visualization error: {exc}")
