# ECG-Based Stress Detection Using HRV

## Overview
This project implements an ECG signal processing pipeline to estimate
stress levels using **Heart Rate Variability (HRV)** parameters.
The objective is to study how variations in RR intervals reflect
autonomic nervous system activity related to stress.

This is an academic biomedical engineering project focused on
signal analysis and physiological interpretation.

## Signal Acquisition (Hardware)
• ECG signals acquired using **AD8232 ECG front-end**  
• Data acquisition performed using **Arduino Uno**  
• Analog ECG output streamed via serial communication  
• Raw ECG data processed offline in Python for HRV analysis  

> Arduino acquisition code is available in the `arduino/` directory.

## Methodology
• ECG signal preprocessing (noise removal, normalization)  
• R-peak detection from ECG waveform  
• RR interval extraction  
• HRV time-domain feature computation  
• Stress level estimation based on HRV trends  

## Hardware–Software Workflow
1. ECG signal acquired using AD8232 sensor  
2. Arduino streams raw ECG data via serial  
3. ECG signal preprocessed (filtering & normalization)  
4. R-peak detection and RR interval extraction  
5. HRV feature computation  
6. Rule-based stress classification  

## HRV Features Used
• Mean RR interval  
• SDNN (standard deviation of NN intervals)  
• RMSSD (root mean square of successive RR differences)  

## Stress Interpretation
Reduced HRV values typically indicate **higher stress levels** due to
sympathetic nervous system dominance.

## Tools & Technologies
• Python  
• NumPy, SciPy  
• Biomedical signal processing techniques  

## Disclaimer
This project is for **educational and research purposes only**  
and is **not intended for medical diagnosis**.

## Author
Prawin M – Biomedical Engineering
