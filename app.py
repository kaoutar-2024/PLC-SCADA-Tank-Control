import streamlit as st
st.title("Virtual tank supervision")
if "level" not in st.session_state:
    st.session_state.level = 30.0
    st.session_state.pump = False
mode = st.radio("Mode", ["Automatic", "Manual"])
manual = st.checkbox("Manual pump command")
drain = st.slider("Drain per step", 0, 10, 2)
if st.button("Advance simulation"):
    level = st.session_state.level
    pump = st.session_state.pump
    if mode == "Automatic":
        if level <= 20: pump = True
        if level >= 80: pump = False
    else: pump = manual
    if level >= 90: pump = False
    st.session_state.pump = pump
    st.session_state.level = max(0,min(100,level + (5 if pump else 0)-drain))
st.progress(st.session_state.level/100)
st.metric("Level (%)", st.session_state.level)
st.write("Pump:", "ON" if st.session_state.pump else "OFF")
if st.session_state.level >= 90: st.warning("High level")
