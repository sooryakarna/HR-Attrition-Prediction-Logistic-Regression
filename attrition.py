import pandas as pd

# Load dataset
df = pd.read_csv("ibm_hr_employee-attrition.csv")

# Basic info
print(df.shape)
print(df.info())
print(df.describe())
print(df["Attrition"].value_counts())

# Check null values
print(df.isnull().sum())

# Convert target column
df["Attrition"] = df["Attrition"].map({"Yes":1,"No":0})

# Convert categorical to numeric
df = pd.get_dummies(df, drop_first=True)

# Select features
features = ["Age","DailyRate","DistanceFromHome","Education","OverTime_Yes"]

X = df[features]
y = df["Attrition"]

# Train test split
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=2000)
model.fit(X_train, y_train)

# Evaluation
from sklearn.metrics import accuracy_score, confusion_matrix

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Save model
import pickle
pickle.dump(model, open("attrition_model.pkl","wb"))
import pandas as pd

# Load dataset
df = pd.read_csv("ibm_hr_employee-attrition.csv")

# Basic info
print(df.shape)
print(df.info())
print(df.describe())
print(df["Attrition"].value_counts())

# Check null values
print(df.isnull().sum())

# Convert target column
df["Attrition"] = df["Attrition"].map({"Yes":1,"No":0})

# Convert categorical to numeric
df = pd.get_dummies(df, drop_first=True)

# Select features
features = ["Age","DailyRate","DistanceFromHome","Education","OverTime_Yes"]

X = df[features]
y = df["Attrition"]

# Train test split
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=2000)
model.fit(X_train, y_train)

# Evaluation
from sklearn.metrics import accuracy_score, confusion_matrix

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Save model
import pickle
pickle.dump(model, open("attrition_model.pkl","wb"))
