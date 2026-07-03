import pandas as pd
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def train_and_save_model():
    print("Fetching Pima Indians Diabetes dataset...")
    # fetch_openml gets the dataset. Version 1 is the original dataset
    data = fetch_openml(name='diabetes', version=1, as_frame=True, parser='auto')
    
    df = data.frame
    print(df.head())
    
    # The target column is named 'class'. It has values 'tested_positive' and 'tested_negative'.
    # We need to map it to 1 and 0.
    df['class'] = df['class'].map({'tested_positive': 1, 'tested_negative': 0})
    
    X = df.drop('class', axis=1)
    y = df['class']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print("Training Random Forest model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Model trained successfully. Accuracy: {accuracy:.4f}")
    print("Classification Report:")
    print(classification_report(y_test, y_pred))
    
    # Save the model
    model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")

if __name__ == "__main__":
    train_and_save_model()
