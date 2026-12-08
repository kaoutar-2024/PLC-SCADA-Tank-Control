def step(level, pump, automatic, manual, drain):
    """Advance the virtual process by one discrete step."""
    if automatic:
        if level <= 20:
            pump = True
        elif level >= 80:
            pump = False
    else:
        pump = manual
    if level >= 90:
        pump = False
    return max(0.0, min(100.0, level + (5 if pump else 0) - drain)), pump
