#  PROJECT 2: AI Data Classification
#  Intern: Maryam | Internship: DecodeLabs AI Internship
#  Dataset: Iris Flower Dataset (built into scikit-learn)
#  Algorithm: Decision Tree Classifier
# WHAT IS CLASSIFICATION?
# Imagine you see a flower. You look at its petals and sepals
# and decide: "This looks like a Rose." That decision = classification.
# We teach a computer to do the same thing using labelled examples.

import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

print("=" * 55)
print("   PROJECT 2: AI Data Classification — DecodeLabs")
print("=" * 55)

# STEP 1: LOAD THE DATASET

print("\n STEP 1: Loading Dataset...")

iris = load_iris()

# Convert to a DataFrame so it looks like a proper table
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target_names[iris.target]   # add the label column

print(f"    Dataset loaded! Shape: {df.shape}")
print(f"    Rows: {df.shape[0]} flowers  |  Columns: {df.shape[1]}")
print(f"    Classes (flower types): {list(iris.target_names)}")
print("\n   First 5 rows of the dataset:")
print(df.head().to_string(index=False))

# STEP 2: UNDERSTAND THE DATA

print("\n STEP 2: Understanding the Data...")
print(f"\n   How many flowers of each type?")
print(df['species'].value_counts().to_string())
print(f"\n   Basic statistics:")
print(df.describe().round(2).to_string())

# STEP 3: SPLIT DATA — Training vs Testing

print("\n✂️  STEP 3: Splitting Data into Train & Test sets...")

# X = the features (measurements we use to predict)
# y = the labels (what we're trying to predict)
X = df[iris.feature_names]
y = df['species']

# 80% for training, 20% for testing
# Think of it like: study from 80% of the book, exam on 20%
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"    Training set: {len(X_train)} samples (80%)")
print(f"    Testing set:  {len(X_test)} samples (20%)")


# STEP 4: TRAIN THE MODEL

print("\n STEP 4: Training the Classification Model...")

# Decision Tree = a model that learns "if petal length > 2.5, it's probably virginica" etc.
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

print("    Model trained successfully!")


# STEP 5: TEST THE MODEL

print("\n STEP 5: Testing the Model on unseen data...")

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred) * 100
print(f"\n    Model Accuracy: {accuracy:.2f}%")
print(f"\n    Detailed Report:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))


# STEP 6: PREDICT A NEW FLOWER (Bonus!)

print("\n STEP 6: Predicting a NEW flower (real-world use case)...")

# A made-up flower with these measurements
new_flower = [[5.1, 3.5, 1.4, 0.2]]   # [sepal length, sepal width, petal length, petal width]
prediction = model.predict(new_flower)

print(f"   Measurements: sepal_length=5.1, sepal_width=3.5, petal_length=1.4, petal_width=0.2")
print(f"    Model Prediction: This flower is → '{prediction[0]}'")

print("\n" + "=" * 55)
print("    Project 2 Complete! Classification Model Built.")
print("=" * 55)