PROGRAM TankControl
VAR
    Level AT %IW0 : UINT;
    Automatic AT %IX0.0 : BOOL;
    ManualCommand AT %IX0.1 : BOOL;
    Pump AT %QX0.0 : BOOL;
    HighAlarm AT %QX0.1 : BOOL;
END_VAR
(* Virtual level is encoded in tenths of a percent. *)
HighAlarm := Level >= 900;
IF Automatic THEN
    IF Level <= 200 THEN
        Pump := TRUE;
    ELSIF Level >= 800 THEN
        Pump := FALSE;
    END_IF;
ELSE
    Pump := ManualCommand;
END_IF;
IF HighAlarm THEN
    Pump := FALSE;
END_IF;
END_PROGRAM

CONFIGURATION Config0
    RESOURCE Res0 ON PLC
        TASK MainTask(INTERVAL := T#100ms, PRIORITY := 0);
        PROGRAM MainInstance WITH MainTask : TankControl;
    END_RESOURCE
END_CONFIGURATION
