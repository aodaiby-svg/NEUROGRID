import streamlit as st
import pandas as pd

st.set_page_config(page_title="NEUROGRID", layout="wide")
st.title("NEUROGRID Dashboard")
st.warning("Demo data only, not real results")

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
