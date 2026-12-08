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
