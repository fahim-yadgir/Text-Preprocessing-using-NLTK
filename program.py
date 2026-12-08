
import nltk
import string

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')

text = "The students are learning Python programming. They are working on different projects!"

# 1. Convert text into lowercase
lower_text = text.lower()
print("Lowercase:", lower_text)

# 2. Remove punctuation
clean_text = lower_text.translate(str.maketrans('', '', string.punctuation))
print("Without Punctuation:", clean_text)

# 3. Tokenization
tokens = word_tokenize(clean_text)
print("Tokens:", tokens)

# 4. Remove stop words
stop_words = set(stopwords.words('english'))
filtered_words = [word for word in tokens if word not in stop_words]
print("Without Stop Words:", filtered_words)

# 5. Stemming
stemmer = PorterStemmer()
stemmed_words = [stemmer.stem(word) for word in filtered_words]
print("Stemming:", stemmed_words)

# 6. Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(word) for word in filtered_words]
print("Lemmatization:", lemmatized_words)
