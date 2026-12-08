# PLC-SCADA Tank Control

A virtual tank with automatic filling, manual operation and high-level protection. The browser interface makes the control sequence visible without requiring pumps, valves or a physical PLC.

## Architecture
```mermaid
flowchart LR
 U[Operator] --> H[Streamlit interface]
 H --> C[Simulated controller]
 C --> P[Virtual tank]
 P -->|Level feedback| C
 C --> H
```

Automatic mode starts filling at 20% and stops at 80%. A high-level condition disables the simulated pump. The drain setting represents consumption from the tank.

## Run locally
```bash
python -m venv .venv
pip install -r requirements.txt
streamlit run app.py
```
Activate the virtual environment before installing dependencies (on Windows PowerShell: `.venv\\Scripts\\Activate.ps1`).

Open the local URL printed by Streamlit. Select a mode and advance the simulation one step at a time.

## Files

- `app.py`: process model, controller and supervisory interface.
- `plc/tank.st`: equivalent Structured Text logic for further OpenPLC integration.

## Validation plan

Exercise the low and high thresholds, manual mode and high-level override. The interface currently executes Python logic, not the OpenPLC runtime. Modbus and Ignition integration remain future work. This is a software-only demonstration, not a controller for physical equipment.

## Automated checks

Run `python -m unittest discover -s tests -v` from the repository root after installing dependencies. The test suite is provided but has not yet been verified in the target environment.

## Networked supervision lab

The second demonstration separates the virtual process from its operator interface.

```mermaid
flowchart LR
 H[Streamlit SCADA client] <-->|Modbus TCP 1502| S[Python Modbus server]
 S <--> C[Controller and virtual tank]
```

Install the additional dependencies in the activated environment:

```bash
pip install -r requirements-modbus.txt
python modbus_lab.py
```

In a second terminal with the same environment activated:

```bash
streamlit run scada.py
```

The panel polls the holding registers every second. Apply a mode or drain change and observe the level and pump state. See [register map](docs/modbus-map.md) for addresses and scaling.

This demonstration uses a Python Modbus server, not the OpenPLC runtime. The Structured Text source is a reference for a future OpenPLC port. Ignition integration and end-to-end tests are pending. The simulator is local-only and must not be connected to physical equipment.

## Animated process illustration

![Illustrative tank filling cycle](docs/tank-cycle.svg)

This SVG animation illustrates the automatic cycle; it is not a recording of the running application. Some viewers may display only the first frame.

## OpenPLC migration package

![Proposed OpenPLC architecture](docs/openplc-architecture.svg)

The repository includes `plc/openplc_tank.st` with located virtual variables and a cyclic task configuration. See [OpenPLC lab instructions](docs/openplc-lab.md) for the proposed mapping and validation cases. Runtime compilation and the virtual process bridge are not yet verified. The existing Python Modbus lab remains a separate demonstration.

## Automated checks

[View GitHub Actions runs](https://github.com/kaoutar-2024/PLC-SCADA-Tank-Control/actions). The workflow performs selected prototype checks; a successful run does not establish full runtime integration or hardware validation.
