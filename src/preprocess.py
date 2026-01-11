import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_and_preprocess(csv_path):
    """
    Load dataset and scale numerical features
    """
    df = pd.read_csv(csv_path)

    # drop non-numeric / label columns
    X = df.drop(columns=["food", "nutrition_label"], errors="ignore")

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return df, X_scaled
