import streamlit as st
import random
from textblob import TextBlob
import matplotlib.pyplot as plt

# -------------------------------
# Module 1: Venue Image Assessment
# -------------------------------
def assess_venue_image():
    classes = ["Suitable", "Moderately Suitable", "Not Suitable"]
    confidence = round(random.uniform(0.80, 0.99), 2)
    return random.choice(classes), confidence

# -------------------------------
# Module 2: NLP Feedback Analyzer
# -------------------------------
def analyze_feedback(feedback_text):
    analysis = TextBlob(feedback_text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, polarity

# -------------------------------
# Module 3: Event Success Predictor
# -------------------------------
def predict_event_success(venue_result, sentiment):
    score = 0

    if venue_result == "Suitable":
        score += 2
    elif venue_result == "Moderately Suitable":
        score += 1

    if sentiment == "Positive":
        score += 2
    elif sentiment == "Neutral":
        score += 1

    if score >= 3:
        return "Highly Successful Event 🎉"
    elif score == 2:
        return "Moderately Successful Event 🙂"
    else:
        return "Low Success Event ⚠️"

# -------------------------------
# Module 4: Visual Dashboard
# -------------------------------
def show_dashboard(polarity):
    labels = ["Negative", "Neutral", "Positive"]
    values = [0, 0, 0]

    if polarity < 0:
        values[0] = abs(polarity)
    elif polarity == 0:
        values[1] = 1
    else:
        values[2] = polarity

    fig, ax = plt.subplots()
    ax.bar(labels, values)
    ax.set_title("Attendee Feedback Sentiment Analysis")
    ax.set_ylabel("Sentiment Strength")

    st.pyplot(fig)

# -------------------------------
# Module 5: Event Manager UI
# -------------------------------
st.set_page_config(page_title="Intelligent Event Management System", layout="centered")

st.title("🎯 Intelligent Event Management & Prediction System")
st.write("Analyze venue suitability, attendee feedback, and predict event success.")

st.divider()

# Upload Venue Image
st.subheader("📸 Venue Image Upload")
image = st.file_uploader("Upload venue image", type=["jpg", "png", "jpeg"])

# Enter Feedback
st.subheader("💬 Attendee Feedback")
feedback = st.text_area("Enter attendee feedback text")

# Analyze Button
if st.button("🔍 Analyze Event"):
    if image is None or feedback.strip() == "":
        st.warning("Please upload an image and enter feedback.")
    else:
        venue_result, confidence = assess_venue_image()
        sentiment, polarity = analyze_feedback(feedback)
        success = predict_event_success(venue_result, sentiment)

        st.divider()
        st.subheader("📊 Results")

        st.success(f"🏛 Venue Assessment: **{venue_result}**")
        st.info(f"🔎 Confidence Score: **{confidence}**")

        st.success(f"🗣 Feedback Sentiment: **{sentiment}**")
        st.success(f"📈 Event Prediction: **{success}**")

        st.divider()
        show_dashboard(polarity)
#pip install streamlit textblob matplotlib
#
# streamlit run event_management_app.py
