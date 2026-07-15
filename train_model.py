import pandas as pd
import joblib

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

# Load dataset
url = "https://raw.githubusercontent.com/amankharwal/SMS-Spam-Detection/master/spam.csv"

data = pd.read_csv(url, encoding="latin-1")

data = data[["class", "message"]]

X = data["message"]
y = data["class"]

cv = CountVectorizer()

X = cv.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.33,
    random_state=42
)

model = MultinomialNB()

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print("Accuracy:", accuracy)

# Save model
joblib.dump(model, "spam_model.pkl")

# Save vectorizer
joblib.dump(cv, "vectorizer.pkl")

print("Model Saved Successfully!")