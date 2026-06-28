def analyze_missing(df):
    """
    Analyzes the given DataFrame for missing values.

    Parameters:
    df (pd.DataFrame): The DataFrame to analyze.
    
    """
    missing_info = []
    total_rows = len(df)

    for column in df.columns:
        missing_count = df[column].isnull().sum()
        if missing_count > 0:
            missing_percentage = missing_count / total_rows
            missing_info.append({
                "column": column,
                "missing": missing_count,
                "percentage": round(missing_percentage, 3)
            })

    return missing_info
    

    