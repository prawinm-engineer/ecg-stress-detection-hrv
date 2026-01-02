"""
Rule-based stress classification using HRV features
"""

def classify_stress_level(hrv_features):
    """
    Classify stress level based on HRV parameters.

    Parameters:
        hrv_features (dict): HRV feature dictionary

    Returns:
        str: Stress level
    """

    sdnn = hrv_features.get("SDNN", 0)
    rmssd = hrv_features.get("RMSSD", 0)

    # Rule-based stress interpretation
    if sdnn < 0.05 and rmssd < 0.03:
        return "High Stress"
    elif sdnn < 0.1 and rmssd < 0.05:
        return "Moderate Stress"
    else:
        return "Low Stress"
