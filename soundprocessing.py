import numpy as np

def calculate_volumes(bar_values, eq_mode, sensitivity):
    """Convert FFT magnitudes into normalized volumes depending on mode."""
    if eq_mode == "normalized":
        max_value = np.max(bar_values)
        max_value = 1.0 if max_value == 0 or np.isnan(max_value) else max_value
        return [min(v * sensitivity / 20 / max_value, 1.0) for v in bar_values]

    elif eq_mode == "raw":
        return [min(v * sensitivity, 1.0) for v in bar_values]

    elif eq_mode == "logarithmic":
        return [
            min(np.log10(v * sensitivity + 1) / np.log10(sensitivity + 1), 1.0)
            for v in bar_values
        ]

    return [0] * len(bar_values)