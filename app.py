import os
import re
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="SMS/Email Spam Detector", page_icon="📩", layout="centered")

@st.cache_resource
def load_artifacts():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(base_dir, "model", "nb_model.joblib")
    vec_path = os.path.join(base_dir, "model", "tfidf_vectorizer.joblib")
    model = joblib.load(model_path)
    vectorizer = joblib.load(vec_path)
    return model, vectorizer

nb_model, tfidf = load_artifacts()

st.title("📩 SMS / Email Spam Classifier")
st.write("Enter a message below to check whether it is **Spam** or **Ham (Not Spam)** using TF-IDF + Naive Bayes.")

with st.form("spam_form"):
    user_text = st.text_area(
        "Message Text",
        height=140,
        placeholder="e.g., Congratulations! You won a free ₹50,000 voucher. Click here to claim now!"
    )
    submitted = st.form_submit_button("Check Message")

def validate_message(text: str):
    cleaned = text.strip()
    if not cleaned:
        return None, "⚠️ Message cannot be empty. Please type or paste an SMS/email message to analyze."
    if len(cleaned) < 3:
        return None, "⚠️ Message is too short (minimum 3 characters required). Please enter a valid text message."
    if not re.search(r"[a-zA-Z]", cleaned):
        return None, "❌ Invalid input: Message contains only numbers or symbols with no readable words. Please enter valid text."
    return cleaned, None

if submitted:
    valid_text, error_msg = validate_message(user_text)

    if error_msg:
        st.error(error_msg)
    else:
        features = tfidf.transform([valid_text])
        pred = nb_model.predict(features)[0]

        # Handle both numeric (0/1) and string ('ham'/'spam') labels automatically
        is_spam = (str(pred).lower() in ["1", "spam"])

        if hasattr(nb_model, "predict_proba"):
            probs = nb_model.predict_proba(features)[0]
            classes = [str(c).lower() for c in nb_model.classes_]

            if "spam" in classes:
                spam_idx = classes.index("spam")
            elif "1" in classes:
                spam_idx = classes.index("1")
            else:
                spam_idx = 1

            ham_idx = 1 - spam_idx
            spam_prob = float(probs[spam_idx]) * 100
            ham_prob = float(probs[ham_idx]) * 100

            if is_spam:
                st.error(f"🚨 Prediction: **SPAM** (Confidence: **{spam_prob:.2f}%**)")
            else:
                st.success(f"✅ Prediction: **HAM (Not Spam)** (Confidence: **{ham_prob:.2f}%**)")

            prob_df = pd.DataFrame(
                {"Probability (%)": [ham_prob, spam_prob]},
                index=["Ham (Not Spam)", "Spam"]
            )
            st.bar_chart(prob_df)
        else:
            if is_spam:
                st.error("🚨 Prediction: **SPAM**")
            else:
                st.success("✅ Prediction: **HAM (Not Spam)**")