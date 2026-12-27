# ML_MINI_PROJECT.py

from flask import Flask, request, jsonify, render_template
import pandas as pd

# ML libraries
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

app = Flask(__name__)

# ---------------------------
# LOAD DATASET
# ---------------------------
df = pd.read_csv("spam.csv", encoding='latin-1')

df = df[['v1', 'v2']]
df.columns = ['label', 'message']

df['label'] = df['label'].map({'ham': 0, 'spam': 1})
df['message'] = df['message'].str.lower()
# ---------------------------
# FEATURE ENGINEERING
# ---------------------------
vectorizer = TfidfVectorizer(
    stop_words='english',
    ngram_range=(1, 3),   # captures phrases like "free iphone"
    max_features=5000
)
X = vectorizer.fit_transform(df['message'])
y = df['label']

# ---------------------------
# TRAIN-TEST SPLIT
# ---------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------------------
# TRAIN MODEL
# ---------------------------
model = MultinomialNB()
model.fit(X_train, y_train)

# ---------------------------
# EVALUATE MODEL
# ---------------------------
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("\n✅ Model Training Complete")
print(f"📊 Accuracy: {round(accuracy * 100, 2)}%")

# ---------------------------
# ROUTES
# ---------------------------
@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    message = data.get("message", "")

    msg_vector = vectorizer.transform([message])

    prediction = model.predict(msg_vector)[0]
    prob = model.predict_proba(msg_vector)[0]

    return jsonify({
        "prediction": int(prediction),
        "spam_prob": round(prob[1] * 100, 2),
        "ham_prob": round(prob[0] * 100, 2)
    })

# ---------------------------
# RUN
# ---------------------------
if __name__ == '__main__':
    app.run(debug=True)