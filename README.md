# PLC-SCADA Tank Control

Software-only tank process simulation with Structured Text and supervisory control.

## Architecture

```mermaid
flowchart LR
 A[Virtual tank] --> B[PLC logic]
 B --> A
 B <-->|Modbus| C[SCADA]
```

## Status

Initial design. Implementation and validation are pending. No industrial hardware deployment is claimed.
