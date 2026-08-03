# Fingerprint Quality Assessment

## Project Overview

This project evaluates the quality of fingerprint images before they are used for biometric authentication. It checks multiple image quality metrics and provides a composite quality score along with user guidance.

---

## Features

- Blur Detection
- Brightness Detection
- Glare Detection
- ROI (Region of Interest) Completeness
- Ridge Clarity Assessment
- Composite Quality Score (0–100)
- User Guidance for Image Recapture
- Streamlit Web Application

---

## Project Structure

```
fingerprint_quality_assignment/

├── images/
├── outputs/
├── quality_assessment.py
├── quality_app.py
├── test_quality.py
├── requirements.txt
└── README.md
```

---

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

Windows:

```bash
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

---

## Run

Quality Assessment

```bash
python quality_assessment.py
```

Batch Testing

```bash
python test_quality.py
```

Streamlit App

```bash
streamlit run quality_app.py
```

---

## Quality Metrics

- Blur Detection using Variance of Laplacian
- Brightness Analysis
- Glare Detection
- ROI Completeness
- Ridge Clarity using Gabor Filter

---

## Output

The application returns:

- Composite Quality Score
- Pass / Fail Status
- Individual Quality Metrics
- Guidance Message

---

## Author

Praneetha Garladinna