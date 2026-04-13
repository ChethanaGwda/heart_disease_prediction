import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle

# load dataset
data = pd.read_csv("heart.csv")

# split input and output
X = data.drop("target", axis=1)
y = data["target"]

# split train test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=2
)

# train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# save model
pickle.dump(model, open("model.pkl", "wb"))

print("Model trained and saved!")