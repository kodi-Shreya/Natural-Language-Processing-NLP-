from flask import Flask, request, render_template
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, LancasterStemmer, WordNetLemmatizer
from nltk.util import ngrams

# Download once (comment after first run)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    text = request.form.get("text", "")

    # Tokens
    tokens = word_tokenize(text) if text else []

    # Sentences
    sentences = sent_tokenize(text) if text else []

    # Stopwords removal
    stop_words = set(stopwords.words("english"))
    tokens_no_stop = [t for t in tokens if t.lower() not in stop_words]

    # Stemmers
    porter = [PorterStemmer().stem(t) for t in tokens]
    lancaster = [LancasterStemmer().stem(t) for t in tokens]

    # Lemmatizer
    lemmatizer = WordNetLemmatizer()
    lemmas = [lemmatizer.lemmatize(t) for t in tokens]

    # N-grams
    bigrams = list(ngrams(tokens, 2))
    trigrams = list(ngrams(tokens, 3))

    results = {
        "sentences": sentences,
        "tokens": tokens,
        "tokens_no_stop": tokens_no_stop,
        "porter": porter,
        "lancaster": lancaster,
        "lemmas": lemmas,
        "bigrams": bigrams,
        "trigrams": trigrams,
    }

    return render_template("index.html", results=results, text=text)

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
