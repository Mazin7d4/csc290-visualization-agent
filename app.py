import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(
    page_title="CSC 290 Visualization Agent",
    layout="wide"
)

st.title("LLM-Based Agent for Multi-Step Visualization Authoring")
st.caption("Research Prototype - CSC 290")

uploaded_file = st.file_uploader(
    "Upload a CSV dataset",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
    except Exception as exc:
        st.error(f"Could not read the CSV: {exc}")
        st.stop()

    if df.empty:
        st.warning("The dataset is empty.")
        st.stop()

    st.subheader("Dataset Preview")
    st.dataframe(df.head(10))

    columns = df.columns.tolist()
    numeric_columns = df.select_dtypes(include="number").columns.tolist()

    if not numeric_columns:
        st.warning("A numeric column is required for this first prototype.")
        st.stop()

    st.subheader("Visualization")

    x_column = st.selectbox("X-axis", columns)
    y_column = st.selectbox("Y-axis", numeric_columns)

    chart_type = st.selectbox(
        "Chart Type",
        ["Bar", "Line", "Scatter"]
    )

    chart = alt.Chart(df)

    if chart_type == "Bar":
        chart = chart.mark_bar()
    elif chart_type == "Line":
        chart = chart.mark_line()
    else:
        chart = chart.mark_circle(size=80)

    chart = chart.encode(
        x=alt.X(x_column),
        y=alt.Y(y_column),
        tooltip=[x_column, y_column]
    ).interactive()

    st.altair_chart(chart, use_container_width=True)

    with st.expander("View Vega-Lite Specification"):
        st.json(chart.to_dict())

else:
    st.info("Upload a CSV file to begin.")