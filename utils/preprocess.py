import pandas as pd

def load_and_preprocess(path):

    df = pd.read_excel(r"data\fraud2.xlsx")


    print("Original shape:", df.shape)

    # Replace '?' with NA
    df = df.replace("?", pd.NA)

    # Drop ID-like columns if present
    drop_cols = [
        "policy_number",
        "insured_zip",
        "incident_location",
        "auto_model"
    ]

    df = df.drop(columns=[c for c in drop_cols if c in df.columns])

    # Convert dates
    for col in ["policy_bind_date","incident_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
            df[col+"_year"] = df[col].dt.year
            df[col+"_month"] = df[col].dt.month
            df = df.drop(col, axis=1)

    # Convert target
    df["fraud_reported"] = df["fraud_reported"].map({"Y":1,"N":0})

    # Fill missing values
    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].fillna("Unknown")
        else:
            df[col] = df[col].fillna(df[col].median())

    # Encode categorical
    df = pd.get_dummies(df, drop_first=True)

    # Split
    X = df.drop("fraud_reported", axis=1)
    y = df["fraud_reported"]

    print("\nPreprocessing DONE")
    print("Final shape:", X.shape)

    return X, y