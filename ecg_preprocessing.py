"""Reproducible ECG-like pulses and offline zero-phase filtering."""
import numpy as np
from scipy.signal import butter, sosfiltfilt


def simulate(fs=250, swing=0.08):
    t = np.arange(fs * 30) / fs
    signal = 0.15 * np.sin(1.2 * t) + np.random.default_rng(42).normal(0, .018, t.size)
    beats = .5 + np.cumsum(.8 + swing * np.sin(np.arange(35) * 1.5))
    for beat in beats:
        for offset, width, height in [(-.16, .035, .12), (0, .014, 1),
                                      (.035, .013, -.24), (.24, .055, .22)]:
            signal += height * np.exp(-.5 * ((t - beat - offset) / width)**2)
    return signal, beats


def bandpass_filter(signal, fs):
    x = np.asarray(signal, dtype=float)
    if fs < 100 or x.ndim != 1 or x.size < 5 * fs or not np.isfinite(x).all():
        raise ValueError("Expected one finite column, >=5 seconds and fs >=100 Hz")
    if np.ptp(x) == 0:
        raise ValueError("Flat signal")
    sos = butter(4, [0.5, 40], fs=fs, btype="bandpass", output="sos")
    return sosfiltfilt(sos, x)
