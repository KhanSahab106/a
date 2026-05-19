import pandas as pd
import nltk
import string
import seaborn as sns
import matplotlib.pyplot as plt

from nltk.corpus import stopwords

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, confusion_matrix

# Download stopwords
nltk.download('stopwords')

# Load dataset
messages = pd.read_csv('spam_ham_dataset.csv', encoding='latin-1')

# Rename columns
messages = messages.rename(columns={'v1': 'class', 'v2': 'text'})

# Display first rows
print(messages.head())

# Create message length column
messages['length'] = messages['text'].apply(len)

# Histogram
messages.hist(column='length', by='class', bins=50, figsize=(12,5))
plt.show()

# Text processing function
def process_text(text):

    # Remove punctuation
    nopunc = [char for char in text if char not in string.punctuation]
    nopunc = ''.join(nopunc)

    # Remove stopwords
    clean_words = [
        word for word in nopunc.split()
        if word.lower() not in stopwords.words('english')
    ]

    return clean_words

# Train test split
msg_train, msg_test, class_train, class_test = train_test_split(
    messages['text'],
    messages['class'],
    test_size=0.2
)

# Pipeline
pipeline = Pipeline([
    ('bow', CountVectorizer(analyzer=process_text)),
    ('tfidf', TfidfTransformer()),
    ('classifier', MultinomialNB())
])

# Train model
pipeline.fit(msg_train, class_train)

# Predictions
predictions = pipeline.predict(msg_test)

# Results
print(classification_report(class_test, predictions))

# Confusion Matrix
cm = confusion_matrix(class_test, predictions)

# Heatmap
sns.heatmap(cm, annot=True, fmt='d')
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()