"""Virtual process and Modbus controller for a software-only lab."""
import time
from threading import Thread
from pymodbus.datastore import ModbusSequentialDataBlock, ModbusSlaveContext, ModbusServerContext
from pymodbus.server import StartTcpServer
from controller import step

store = ModbusSlaveContext(hr=ModbusSequentialDataBlock(0, [0]*16), zero_mode=True)
store.setValues(3, 0, [300, 0, 1, 0, 2, 0])

def simulate():
    level, pump = 30.0, False
    while True:
        automatic, manual, drain = store.getValues(3, 2, count=3)
        level, pump = step(level, pump, bool(automatic), bool(manual), min(drain, 10))
        store.setValues(3, 0, [round(level*10), int(pump)])
        store.setValues(3, 5, [int(level >= 90)])
        time.sleep(1)

if __name__ == "__main__":
    Thread(target=simulate, daemon=True).start()
    StartTcpServer(context=ModbusServerContext(slaves=store, single=True), address=("127.0.0.1", 1502))
