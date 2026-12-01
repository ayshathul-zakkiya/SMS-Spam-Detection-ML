
import streamlit as st
import pickle
import joblib
import re
import os

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------
st.set_page_config(
    page_title="SMS Spam Detection",
    page_icon="📩",
    layout="centered"
)

# -----------------------------------
# LOAD MODEL AND VECTORIZER
# -----------------------------------
@st.cache_resource
def load_model():

    model_path = "spam_model.pkl"
    vectorizer_path = "tfidf_vectorizer.pkl"

    if not os.path.exists(model_path):
        raise FileNotFoundError("spam_model.pkl is missing!")

    if not os.path.exists(vectorizer_path):
        raise FileNotFoundError("tfidf_vectorizer.pkl is missing!")

    # Load model
    try:
        model = joblib.load(model_path)
    except Exception:
        with open(model_path, "rb") as file:
            model = pickle.load(file)

    # Load vectorizer
    try:
        vectorizer = joblib.load(vectorizer_path)
    except Exception:
        with open(vectorizer_path, "rb") as file:
            vectorizer = pickle.load(file)

    return model, vectorizer


# -----------------------------------
# GIBBERISH DETECTION
# -----------------------------------
def looks_like_gibberish(message):

    message = message.lower().strip()

    if not message:
        return True

    words = re.findall(r"[a-z]+", message)

    if not words:
        return True

    common_words = {
        "the", "and", "you", "your", "are", "was", "were",
        "have", "has", "had", "this", "that", "with", "from",
        "what", "when", "where", "who", "why", "how", "will",
        "would", "could", "should", "can", "for", "not", "but",
        "hello", "hi", "hey", "good", "morning", "evening",
        "please", "thank", "thanks", "today", "tomorrow",
        "college", "class", "come", "coming", "going", "home",
        "love", "dear", "free", "call", "text", "message",
        "money", "urgent", "winner", "win", "claim", "offer",
        "cash", "prize", "gift", "reply", "send", "phone",
        "number", "meeting", "friend", "work", "time", "okay"
    }

    def invalid_word(word):

        if len(word) <= 3:
            return False

        if word in common_words:
            return False

        vowels = "aeiou"

        vowel_count = sum(
            1 for character in word
            if character in vowels
        )

        if vowel_count == 0:
            return True

        if len(word) >= 5 and vowel_count / len(word) < 0.20:
            return True

        if re.search(r"[^aeiou]{4,}", word):
            return True

        keyboard_patterns = [
            "asdf", "qwer", "zxcv", "hjkl",
            "qwerty", "asdfgh", "zxcvbn"
        ]

        if any(pattern in word for pattern in keyboard_patterns):
            return True

        if re.search(r"(.)\1{3,}", word):
            return True

        return False

    invalid_words = [
        word for word in words
        if invalid_word(word)
    ]

    if len(invalid_words) == len(words):
        return True

    if len(words) >= 2:
        if len(invalid_words) / len(words) >= 0.75:
            return True

    return False


# -----------------------------------
# LOAD MODEL
# -----------------------------------
try:
    model, vectorizer = load_model()

except Exception as error:

    st.error("Unable to load the ML model files.")

    st.write(
        "Please check spam_model.pkl and "
        "tfidf_vectorizer.pkl."
    )

    st.code(str(error))
    st.stop()


# -----------------------------------
# APP INTERFACE
# -----------------------------------
st.title("📩 SMS Spam Detection")

st.write(
    "Enter an SMS message below to check whether "
    "it is Spam or Normal."
)

st.markdown("---")

message = st.text_area(
    "Enter your message:",
    placeholder="Type your SMS message here...",
    height=150
)


# -----------------------------------
# PREDICTION
# -----------------------------------
if st.button("Predict Message", use_container_width=True):

    if not message.strip():

        st.warning("⚠️ Please enter a message.")

    elif looks_like_gibberish(message):

        # Gibberish is treated as suspicious / spam
        st.error("🚨 SPAM MESSAGE")

        st.write(
            "This message is suspicious or meaningless "
            "and has been classified as Spam."
        )

    else:

        try:

            message_vector = vectorizer.transform([message])

            prediction = model.predict(message_vector)[0]

            prediction = str(prediction).lower().strip()

            st.markdown("---")

            if prediction in ["spam", "1", "1.0"]:

                st.error("🚨 SPAM MESSAGE")

                st.write(
                    "This message has been classified as Spam."
                )

            elif prediction in [
                "ham", "normal", "not spam", "0", "0.0"
            ]:

                st.success("✅ NORMAL MESSAGE")

                st.write(
                    "This message has been classified as Normal."
                )

            else:

                st.info(f"Prediction: {prediction}")

        except Exception as error:

            st.error("Prediction failed.")

            st.code(str(error))
