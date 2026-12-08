PROGRAM TankControl
VAR
    Level : REAL;
    Automatic : BOOL;
    ManualCommand : BOOL;
    Pump : BOOL;
    HighAlarm : BOOL;
END_VAR
HighAlarm := Level >= 90.0;
IF Automatic THEN
    IF Level <= 20.0 THEN Pump := TRUE; END_IF;
    IF Level >= 80.0 THEN Pump := FALSE; END_IF;
ELSE
    Pump := ManualCommand;
END_IF;
IF HighAlarm THEN Pump := FALSE; END_IF;
END_PROGRAM
