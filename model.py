import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load dataset
data = pd.read_csv("D:/smart_diet/dataset.csv")

# Features & Labels
X = data[['age', 'weight', 'height']]
y = data['goal']

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Prediction function
def predict_goal(age, weight, height):
    return model.predict([[age, weight, height]])[0]