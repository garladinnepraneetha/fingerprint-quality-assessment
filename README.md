# Fingerprint Quality Assessment

## Overview
This project is a Python-based Fingerprint Quality Assessment System that evaluates the quality of fingerprint images before they are used for biometric recognition. The application analyzes multiple image quality metrics such as blur, brightness, glare, ROI completeness, and ridge clarity. It then calculates a composite quality score, provides a PASS/FAIL decision, and gives guidance to improve image capture quality.

---

## Features

- Blur Detection
- Brightness Detection
- Glare Detection
- ROI Completeness
- Ridge Clarity Analysis
- Composite Quality Score (0–100)
- PASS / FAIL Decision
- User Guidance Messages
- Streamlit Web Interface
- Batch Testing of Multiple Images

---

## Technologies Used

- Python
- OpenCV
- Streamlit
- NumPy

---

## Project Structure

```
fingerprint_quality_assignment/
│
├── images/
│   ├── good/
│   ├── blurry/
│   ├── dark/
│   └── glare/
│
├── outputs/
│   └── test_results.txt
│
├── quality_assessment.py      # Core quality assessment logic
├── quality_app.py             # Streamlit web application
├── test_quality.py            # Batch testing script
├── requirements.txt           # Project dependencies
├── README.md                  # Project documentation
├── Report.md                  # Detailed project report
└── Fingerprint_Quality_Assessment_Report.docx
```

---

## Quality Checks

The system performs the following image quality assessments:

1. Blur Detection using Variance of Laplacian
2. Brightness Analysis using Mean Intensity
3. Glare Detection using High-Intensity Pixel Analysis
4. ROI (Region of Interest) Completeness Check
5. Ridge Clarity Measurement using Gabor Filter

Each quality check contributes **20 points** to the composite score.

Maximum Score = **100**

Passing Score = **60**

---

## Installation

Clone the repository:

```bash
git clone https://github.com/garladinnepraneetha/fingerprint-quality-assessment.git
```

Move into the project directory:

```bash
cd fingerprint-quality-assessment
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Launch the Streamlit application:

```bash
streamlit run quality_app.py
```

Open your browser and visit:

```
http://localhost:8501
```

---

## Running Batch Tests

Execute:

```bash
python test_quality.py
```

This evaluates all images inside the `images/` folder and saves the results in:

```
outputs/test_results.txt
```

---

## Sample Output

- Composite Quality Score
- PASS / FAIL Status
- Individual Quality Metrics
- User Guidance Message

Example:

```
Composite Score : 100
Passed          : True
Guidance        : Good capture - Ready for processing.
```

---

## Future Improvements

- Adaptive Threshold Selection
- Machine Learning-based Quality Prediction
- Fingerprint Segmentation
- NFIQ 2.0 Quality Score Integration
- Real-time Camera Capture Support

---

## Author

**Praneetha Garladinne**

Fingerprint Quality Assessment Assignment