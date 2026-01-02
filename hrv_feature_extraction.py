"""
HRV feature extraction from ECG signal
"""

import numpy as np
from scipy.signal import find_peaks

def detect_r_peaks(ecg_signal, fs):
    """
    Detect R-peaks in ECG signal using peak detection.

    Parameters:
        ecg_signal (array): Preprocessed ECG signal
        fs (int): Sampling frequency (Hz)

    Returns:
        array: Indices of detected R-peaks
    """

    # Minimum distance between peaks (~0.6s)
    min_distance = int(0.6 * fs)

    peaks, _ = find_peaks(
        ecg_signal,
        distance=min_distance,
        height=np.mean(ecg_signal)
    )

    return peaks


def compute_rr_intervals(r_peaks, fs):
    """
    Compute RR intervals (seconds) from R-peak indices.
    """

    rr_intervals = np.diff(r_peaks) / fs
    return rr_intervals


def extract_hrv_features(rr_intervals):
    """
    Extract time-domain HRV features.

    Returns:
        dict: HRV features
    """

    mean_rr = np.mean(rr_intervals)
    sdnn = np.std(rr_intervals)
    rmssd = np.sqrt(np.mean(np.diff(rr_intervals) ** 2))

    return {
        "Mean_RR": mean_rr,
        "SDNN": sdnn,
        "RMSSD": rmssd
    }
