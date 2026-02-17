import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import ssl

try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context
# ------------------
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
except LookupError:
    print("Downloading NLTK datasets...")
    nltk.download('punkt')
    nltk.download('stopwords')

def tokenize_and_remove_stopwords(text, language='english'):
    """Breaks text into words and removes common stop words (e.g., 'the', 'is')."""
    # Tokenize
    tokens = word_tokenize(text)
    
    # Remove stop words
    stop_words = set(stopwords.words(language))
    filtered_tokens = [word for word in tokens if word.isalnum() and word not in stop_words]
    
    return filtered_tokens