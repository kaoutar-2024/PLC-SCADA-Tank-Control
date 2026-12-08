# OpenPLC software-only lab

## Purpose

Port the virtual tank controller to IEC 61131-3 Structured Text. This is a proposed runtime integration, not a verified deployment.

## I/O mapping

| Variable | IEC location | Type |
|---|---|---|
| Level | %IW0 | UINT |
| Automatic | %IX0.0 | BOOL |
| ManualCommand | %IX0.1 | BOOL |
| Pump | %QX0.0 | BOOL |
| HighAlarm | %QX0.1 | BOOL |

Level is expressed in tenths of a percent. The program requests a 100 ms task interval.

## Runtime preparation

Install OpenPLC Editor and Runtime using the official project documentation. Create a Structured Text project and reproduce the variables and logic in openplc_tank.st. Configure the task and compile for the installed runtime version. Use only a software simulation target; do not attach physical I/O. Verify the runtime's actual address mapping before attempting Modbus integration.

## Validation cases

| Virtual input | Expected output |
|---|---|
| Automatic, level 200 | Pump on |
| Automatic, level 800 | Pump off |
| Manual command on, level 950 | Pump off, alarm on |
| Manual command off, level 300 | Pump off |

Record actual results only after executing the runtime. The existing Python SCADA client uses a different register map and cannot be treated as an OpenPLC client without adaptation. MATIEC translation to C passed in CI. Full OpenPLC runtime execution, virtual I/O bridge and Ignition integration remain pending.

## Verified compiler result

[MATIEC CI run](https://github.com/kaoutar-2024/PLC-SCADA-Tank-Control/actions/runs/48159157573) completed successfully and uploaded generated C sources. This is a compiler check, not a runtime or hardware test.
