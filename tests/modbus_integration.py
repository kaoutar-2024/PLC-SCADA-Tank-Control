"""Integration check for the software-only virtual process."""
import subprocess
import sys
import time
from pathlib import Path
from pymodbus.client import ModbusTcpClient

root = Path(__file__).resolve().parents[1]
process = subprocess.Popen([sys.executable, str(root/"modbus_lab.py")])
client = ModbusTcpClient("127.0.0.1", port=1502)
def wait_for(predicate, timeout=10):
    deadline = time.monotonic()+timeout
    while time.monotonic()<deadline:
        if predicate():
            return
        time.sleep(.2)
    raise AssertionError("Virtual process did not reach expected state")
def read():
    result = client.read_holding_registers(0, count=6, slave=1)
    assert not result.isError(), result
    return result.registers
try:
    wait_for(client.connect)
    assert not client.write_registers(2,[0,1,0],slave=1).isError()
    wait_for(lambda: read()[1]==1)
    initial=read()[0]
    wait_for(lambda: read()[0]>initial)
    assert not client.write_registers(2,[0,0,2],slave=1).isError()
    wait_for(lambda: read()[1]==0)
    initial=read()[0]
    wait_for(lambda: read()[0]<initial)
    print("Virtual Modbus read/write and level response verified")
finally:
    client.close()
    process.terminate()
    try: process.wait(timeout=5)
    except subprocess.TimeoutExpired: process.kill(); process.wait()
