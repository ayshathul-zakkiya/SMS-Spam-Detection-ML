import streamlit as st
import joblib

# Load trained ML files
model = joblib.load("spam_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")

st.set_page_config(page_title="SMS Spam Detector", page_icon="📱")

st.title("📱 SMS Spam Detection System")
st.write("Machine Learning powered message classification")

message = st.text_area(
    "Enter your SMS message:",
    placeholder="Type your message here..."
)

if st.button("Predict Message"):

    if message.strip() == "":
        st.warning("Please enter a message.")

    else:
        message_vector = tfidf.transform([message])

        prediction = model.predict(message_vector)[0]

        probabilities = model.predict_proba(message_vector)[0]

        predicted_index = list(model.classes_).index(prediction)

        confidence = probabilities[predicted_index] * 100

        if prediction == "spam":
            st.error("🚨 This message is SPAM")
        else:
            st.success("✅ This message is NORMAL (HAM)")

        st.metric("Confidence", f"{confidence:.2f}%")

        st.info("This prediction may not always be correct.")

st.divider()
st.caption("Machine Learning Final Project")