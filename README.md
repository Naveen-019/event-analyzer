# Intelligent Event Management & Prediction System

A simple Streamlit app that:
- Simulates venue suitability assessment from an uploaded venue image
- Analyzes attendee feedback sentiment using TextBlob
- Predicts overall event success based on venue and sentiment signals
- Displays a basic sentiment visualization

## Requirements

- Python 3.9+
- See `requirements.txt`

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## Usage

1. Upload a venue image (`.jpg`, `.png`, `.jpeg`).
2. Enter attendee feedback text.
3. Click **Analyze Event** to view venue assessment, sentiment, prediction, and chart.

## Notes

- Venue assessment is currently simulated (randomized) and does not perform real image analysis.
- Sentiment is computed from TextBlob polarity.
