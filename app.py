import streamlit as st
import joblib

# Load saved model
model = joblib.load("spam_model.pkl")

# Load vectorizer
cv = joblib.load("vectorizer.pkl")

# Page Title
st.set_page_config(page_title="Spam Detection", page_icon="📩")

st.title("📩 Spam Detection System")

st.write("Detect whether a message is Spam or Not Spam using Machine Learning.")

message = st.text_area("Enter your message")

if st.button("Predict"):

    if message.strip() == "":
        st.warning("Please enter a message.")
    else:

        message_vector = cv.transform([message])

        prediction = model.predict(message_vector)

        probabilities = model.predict_proba(message_vector)

        ham_index = list(model.classes_).index("ham")
        spam_index = list(model.classes_).index("spam")

        ham_confidence = probabilities[0][ham_index] * 100
        spam_confidence = probabilities[0][spam_index] * 100

        st.subheader("Prediction")

        if prediction[0] == "spam":
            st.error("🚨 SPAM")
            st.write(f"Confidence : {spam_confidence:.2f}%")
        else:
            st.success("✅ NOT SPAM")
            st.write(f"Confidence : {ham_confidence:.2f}%")

        st.write("Model Accuracy : 98.42%")