<h1 align="center">PLC-SCADA Tank Control</h1>
<p align="center"><strong>Software-only process automation and supervisory monitoring</strong></p>
<p align="center">Python · Modbus TCP · Streamlit · Structured Text</p>
<p align="center"><a href="https://github.com/kaoutar-2024/PLC-SCADA-Tank-Control/actions/runs/48156411447"><img alt="Verified workflow" src="https://img.shields.io/badge/verified%20workflow-passed-brightgreen"></a> <a href="https://github.com/kaoutar-2024/PLC-SCADA-Tank-Control/actions"><img alt="CI" src="https://github.com/kaoutar-2024/PLC-SCADA-Tank-Control/actions/workflows/checks.yml/badge.svg"></a> <img alt="Scope" src="https://img.shields.io/badge/scope-software%20prototype-blue"></p>

## Highlights

- Virtual tank and automatic/manual modes
- Separate Modbus server and SCADA client
- Structured Text migration reference
- Automated virtual process integration test

## Visual overview

![Architecture](docs/openplc-architecture.svg)

![Illustrative animation](docs/tank-cycle.svg)

[Verified test results](https://github.com/kaoutar-2024/PLC-SCADA-Tank-Control/actions/runs/48156411447) · [Demo export workflow](https://github.com/kaoutar-2024/PLC-SCADA-Tank-Control/actions/runs/48157180048) · [Validation scope and limitations](docs/validation.md)

The demo export workflow passed and its artifact is available: **[Download demonstration archive (GIF / MP4)](https://github.com/kaoutar-2024/PLC-SCADA-Tank-Control/actions/runs/48157180048/artifacts/16213117231)**. GitHub sign-in may be required. This archive expires on March 8, 2027; rerun the workflow to regenerate it. These are generated simulations, not recordings of a physical installation.

## Generated simulation

![Virtual tank controller simulation](docs/media/demo.gif)

[View MP4 demonstration](docs/media/demo.mp4)

Generated using the Python controller, not an OpenPLC runtime or a physical tank.

## Project details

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

Exercise the low and high thresholds, manual mode and high-level override. The interface currently executes Python logic, not the OpenPLC runtime. The Python Modbus lab is implemented; Ignition remains future work. This is a software-only demonstration, not a controller for physical equipment.

## Automated checks

Run `python -m unittest discover -s tests -v` from the repository root after installing dependencies. The unit tests passed in GitHub Actions.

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

This demonstration uses a Python Modbus server, not the OpenPLC runtime. The Structured Text source is a reference for a future OpenPLC port. The virtual Modbus integration test passed; Ignition remains unverified. The simulator is local-only and must not be connected to physical equipment.

## Animated process illustration

![Illustrative tank filling cycle](docs/tank-cycle.svg)

This SVG animation illustrates the automatic cycle; it is not a recording of the running application. Some viewers may display only the first frame.

## OpenPLC migration package

![Proposed OpenPLC architecture](docs/openplc-architecture.svg)

The repository includes `plc/openplc_tank.st` with located virtual variables and a cyclic task configuration. See [OpenPLC lab instructions](docs/openplc-lab.md) for the proposed mapping and validation cases. Runtime compilation and the virtual process bridge are not yet verified. The existing Python Modbus lab remains a separate demonstration.

## Automated checks

[View GitHub Actions runs](https://github.com/kaoutar-2024/PLC-SCADA-Tank-Control/actions). The workflow performs selected prototype checks; a successful run does not establish full runtime integration or hardware validation.

## Actual browser capture

![Running local simulation interface](docs/media/tank-ui.png)

Captured automatically in Chromium during the local software integration lab.
