from sklearn.preprocessing import LabelEncoder

def create_nutrition_labels(df):
    """
    Create Low / Medium / High nutrition labels
    """

    def nutrition_category(calories):
        if calories < 100:
            return "Low"
        elif calories < 300:
            return "Medium"
        else:
            return "High"

    df["nutrition_label"] = df["Caloric Value"].apply(nutrition_category)

    le = LabelEncoder()
    y = le.fit_transform(df["nutrition_label"])

    return df, y, le
