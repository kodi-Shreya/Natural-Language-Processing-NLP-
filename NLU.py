import streamlit as st
import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Download resources (run once)
nltk.download('punkt')
nltk.download('wordnet')

# Initialize stemmer & lemmatizer
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

# Streamlit App
st.set_page_config(page_title="Lemmatization & Stemming", page_icon="📘", layout="centered")

st.title("📘 Lemmatization & Stemming Tool")

st.write("Enter your text below and see the *Stemming* and *Lemmatization* results.")

# Text input
text = st.text_area("✍ Enter text:", height=150, placeholder="Type your sentence here...")

if st.button("Process"):
    if text.strip() == "":
        st.warning("⚠ Please enter some text to process.")
    else:
        words = nltk.word_tokenize(text)

        stemmed_words = [stemmer.stem(word) for word in words]
        lemmatized_words = [lemmatizer.lemmatize(word) for word in words]

        # Display results
        st.subheader("✅ Results")
        st.markdown(f"*Original Text:* {text}")
        st.markdown(f"*Stemming:* {' '.join(stemmed_words)}")
        st.markdown(f"*Lemmatization:* {' '.join(lemmatized_words)}")
