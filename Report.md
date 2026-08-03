# Fingerprint Quality Assessment Report

## Objective

The objective of this project is to assess the quality of fingerprint images before biometric authentication. Poor-quality fingerprints can reduce recognition accuracy; therefore, the system evaluates multiple quality metrics and provides guidance to the user.

---

## Methodology

The application performs the following quality checks:

1. Blur Detection
2. Brightness Detection
3. Glare Detection
4. ROI Completeness
5. Ridge Clarity

Each metric contributes to a composite quality score between 0 and 100.

---

## Technologies Used

- Python
- OpenCV
- Streamlit

---

## Results

The system successfully evaluates fingerprint quality, calculates a composite score, and provides guidance for improving image capture.

Example:

Composite Score: 80

Status: PASS

Guidance:
Glare detected. Avoid direct light on the finger.

---

## Future Improvements

- Adaptive thresholds
- Machine learning–based quality assessment
- Better ROI segmentation
- Automatic glare removal