def to_minutes(value, unit):
    if unit == "hours":
        return value * 60, "minutes"
    return value, unit