import streamlit as st
from pymodbus.client import ModbusTcpClient

st.set_page_config(page_title="Tank SCADA Lab", layout="wide")
st.title("Tank SCADA Lab")
st.caption("Virtual process • Modbus TCP • local demonstration")

@st.fragment(run_every="1s")
def panel():
    client = ModbusTcpClient("127.0.0.1", port=1502, timeout=1)
    try:
        if not client.connect():
            st.error("Simulator offline. Start modbus_lab.py.")
            return
        response = client.read_holding_registers(0, 6, slave=1)
        if response.isError():
            st.error("Modbus read failed")
            return
        level, pump, auto, manual, drain, alarm = response.registers
        a,b,c = st.columns(3)
        a.metric("Level (%)", level/10)
        b.metric("Pump", "ON" if pump else "OFF")
        c.metric("Alarm", "HIGH" if alarm else "Normal")
        st.progress(min(1.0, level/1000))
        with st.form("commands"):
            mode = st.radio("Mode", ["Manual","Automatic"], index=int(bool(auto)))
            command = st.checkbox("Manual pump", value=bool(manual))
            consumption = st.slider("Drain per step",0,10,min(drain,10))
            if st.form_submit_button("Apply"):
                result = client.write_registers(2,[int(mode=="Automatic"),int(command),consumption],slave=1)
                if result.isError():
                    st.error("Command rejected")
                else:
                    st.success("Command sent")
    finally:
        client.close()

panel()
