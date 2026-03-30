def feature_engineer(df):
    df = df.copy()
    df["TENURE_GROUP"] = pd.cut(df["tenure"], bins=[0, 12, 24, 48, 72], labels=[1,2,3,4])
    return df