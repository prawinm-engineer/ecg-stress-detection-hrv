"""Report within-recording differences without inferring psychological state."""


def compare(current, reference):
    key = "RMSSD (ms)"
    delta = current[key] - reference[key]
    return f"RMSSD change vs reference: {delta:+.1f} ms"


def stress_band(stats):
    """Illustrative two-feature rule with thresholds in milliseconds."""
    spread, change = stats["SDRR (ms)"], stats["RMSSD (ms)"]
    if spread < 50 and change < 30:
        return "high"
    if spread < 100 and change < 50:
        return "moderate"
    return "low"
