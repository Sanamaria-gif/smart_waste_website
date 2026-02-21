import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_csv('data/bins.csv')

# Assume level column contains percentage (or create a category)
# For example:
# If level > 80 → Full
# If level > 40 → Medium
# Else → Low

def classify(level):
    if level > 80:
        return "Full"
    elif level > 40:
        return "Medium"
    else:
        return "Low"

df['status'] = df['level'].apply(classify)

# Feature
X = df[['level']]

# Target
y = df['status']

# Train
model = RandomForestClassifier()
model.fit(X, y)

# Save
pickle.dump(model, open('model.pkl', 'wb'))

print("Model retrained successfully!")