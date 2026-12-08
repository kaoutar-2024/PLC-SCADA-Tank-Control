# Virtual Modbus register map

Holding registers, zero-based addresses, unit ID 1. Local TCP port 1502.

| Address | Meaning | Encoding | Access convention |
|---|---|---|---|
| 0 | Level | 0–1000, tenths of percent | Read |
| 1 | Pump state | 0/1 | Read |
| 2 | Automatic mode | 0/1 | Read/write |
| 3 | Manual command | 0/1 | Read/write |
| 4 | Drain | 0–10 | Read/write |
| 5 | High-level alarm | 0/1 | Read |

Access conventions are not enforced by the simulator. The server binds to loopback only. No physical outputs are connected.

## OpenPLC migration

The Structured Text example in plc/tank.st is a reference implementation. To migrate, create a project in OpenPLC Editor, map virtual inputs and outputs, compile and test the program in the runtime. The Python Modbus server is not OpenPLC; runtime integration is still pending.
