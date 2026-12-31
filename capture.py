"""Read numbered ADC frames from the 200 Hz bench sketch."""
import time
import numpy as np


def read_frames(port, count):
    values = []
    previous = None
    for _ in range(count):
        line = port.readline()
        if not line:
            raise ValueError("Serial timeout")
        if line.strip() == b"OVERRUN":
            raise ValueError("Sampling deadline missed")
        index, sample = map(int, line.split(b","))
        if previous is not None and index != previous + 1:
            raise ValueError("Missing serial sample")
        if not 0 <= sample <= 1023:
            raise ValueError("Check lead status and ADC range")
        previous = index
        values.append(sample)
    return np.array(values)


def capture(name, seconds):
    try:
        import serial
    except ImportError:
        raise ValueError("Install requirements-serial.txt for hardware capture") from None
    with serial.Serial(name, 115200, timeout=3) as port:
        time.sleep(2)
        port.reset_input_buffer()
        port.readline()
        return read_frames(port, seconds * 200)
