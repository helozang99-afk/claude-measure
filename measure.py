CONVERSIONS = {
    ("cm", "m"): 0.01,
    ("m", "cm"): 100,
    ("km", "m"): 1000,
    ("m", "km"): 0.001,
    ("kg", "g"): 1000,
    ("g", "kg"): 0.001,
}


def convert(value, from_unit, to_unit):
    """Convert a value from one unit to another."""
    if from_unit == to_unit:
        return value
    key = (from_unit, to_unit)
    if key not in CONVERSIONS:
        raise ValueError(f"Unsupported conversion: {from_unit} -> {to_unit}")
    return value * CONVERSIONS[key]
