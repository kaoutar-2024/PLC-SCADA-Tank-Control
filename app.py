import streamlit as st
from controller import step

st.set_page_config(page_title="Tank supervision", layout="wide")
st.title("Virtual tank supervision")
if "level" not in st.session_state:
    st.session_state.level = 30.0
    st.session_state.pump = False
    st.session_state.history = [30.0]
mode = st.sidebar.radio("Mode", ["Automatic", "Manual"])
manual = st.sidebar.checkbox("Manual pump command")
drain = st.sidebar.slider("Drain per step", 0, 10, 2)
if st.button("Advance simulation"):
    level, pump = step(st.session_state.level, st.session_state.pump, mode == "Automatic", manual, drain)
    st.session_state.level, st.session_state.pump = level, pump
    st.session_state.history.append(level)
a,b = st.columns(2)
a.metric("Tank level (%)", st.session_state.level)
b.metric("Pump", "ON" if st.session_state.pump else "OFF")
st.progress(st.session_state.level/100)
if st.session_state.level >= 90:
    st.warning("High level")
st.line_chart(st.session_state.history)
