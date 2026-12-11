
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline


training_texts = [
    "I love this college",
    "The teaching is excellent",
    "I am very happy",
    "The facilities are wonderful",
    "I enjoyed the event",
    "This is a great experience",

    "I hate this experience",
    "The service is very poor",
    "I am disappointed",
    "The facilities are terrible",
    "This is a bad experience",
    "I am unhappy with the result"
]

training_labels = [
    "positive", "positive", "positive",
    "positive", "positive", "positive",

    "negative", "negative", "negative",
    "negative", "negative", "negative"
]


model = Pipeline([
    ("vectorizer", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])

model.fit(training_texts, training_labels)


def predict_sentiment(text):

    prediction = model.predict([text])

    return prediction[0]
