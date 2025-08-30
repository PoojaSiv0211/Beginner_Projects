from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

DATA = [
    ("Scientists confirm water found on Mars.", 1),
    ("Government confirms aliens replaced the prime minister.", 0),
    ("New vaccine shows 95% efficacy in trials.", 1),
    ("Earth is flat and NASA edits all satellite photos.", 0),
    ("Researchers develop faster battery technology using silicon anodes.", 1),
    ("Drinking bleach cures all diseases, says viral post.", 0),
    ("AI model helps detect diabetes complications earlier.", 1),
    ("Time travelers reveal lottery numbers in secret forum.", 0),
    ("Climate study shows rapid warming in the last decade.", 1),
    ("Moon is made of cheese according to anonymous blog.", 0),
]

texts, labels = zip(*DATA)
X_train, X_test, y_train, y_test = train_test_split(texts, labels, test_size=0.3, random_state=42, stratify=labels)
pipe = Pipeline([("tfidf", TfidfVectorizer()), ("clf", LogisticRegression(max_iter=1000))])
pipe.fit(X_train, y_train)
pred = pipe.predict(X_test)
print(classification_report(y_test, pred, digits=3))
