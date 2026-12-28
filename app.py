import streamlit as st
import pandas as pd

st.set_page_config(page_title="NEUROGRID", layout="wide")
st.title("NEUROGRID Dashboard")
st.info("Test scenario: Hospital B's labels were flipped on purpose from round 2")

data = pd.read_csv("metrics.csv")
names = ["Hospital A", "Hospital B", "Hospital C"]

for col, name in zip(st.columns(3), names):
    last = data[data["hospital"] == name].iloc[-1]
    with col:
        st.subheader(name)
        st.metric("Accuracy", f"{last['accuracy']:.2f}")
        st.metric("AUC", f"{last['auc']:.2f}")
        st.write("Status:", last["status"])
st.subheader("Accuracy per round")
st.line_chart(data.pivot(index="round", columns="hospital", values="accuracy"))

st.subheader("All results")
st.dataframe(data)
st.subheader("AUC per round")
st.line_chart(data.pivot(index="round", columns="hospital", values="auc"))

for name in names:
    if data[data["hospital"] == name].iloc[-1]["status"] == "Offline":
        st.error(f"{name} is offline")
        st.subheader("Model comparison (mean of 3 hospitals, 5 seeds)")
st.table(pd.DataFrame({
    "Model": ["Local only", "Centralized"],
    "Accuracy": ["0.786 ± 0.025", "0.799 ± 0.012"],
    "AUC": ["0.796 ± 0.034", "0.823 ± 0.027"],
}))