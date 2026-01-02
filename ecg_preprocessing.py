"""
ECG signal preprocessing utilities
"""

import numpy as np
from scipy.signal import butter, filtfilt

def bandpass_filter(ecg_signal, fs, lowcut=0.5, highcut=40.0, order=4):
    """
    Bandpass filter for ECG signal to remove baseline wander and high-frequency noise.
    
    Parameters:
        ecg_signal (array): Raw ECG signal
        fs (int): Sampling frequency (Hz)
        lowcut (float): Low cutoff frequency
        highcut (float): High cutoff frequency

    Returns:
        array: Filtered ECG signal
    """

    nyquist = 0.5 * fs
    low = lowcut / nyquist
    high = highcut / nyquist

    b, a = butter(order, [low, high], btype='band')
    filtered_ecg = filtfilt(b, a, ecg_signal)

    return filtered_ecg


def normalize_signal(ecg_signal):
    """
    Normalize ECG signal to zero mean and unit variance.
    """

    ecg_signal = ecg_signal - np.mean(ecg_signal)
    ecg_signal = ecg_signal / np.std(ecg_signal)

    return ecg_signal
