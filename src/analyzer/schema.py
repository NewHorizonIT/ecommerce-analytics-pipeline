import pandas as pd

def analyze_schema(df):
    """
    Analyze the schema of a DataFrame and return a summary of its columns.

    Parameters:
    df (pd.DataFrame): The DataFrame to analyze.

    Returns:
    pd.DataFrame: A summary DataFrame containing column names, nullable status, and data types.
    """
    schema_summary = pd.DataFrame({
        'Column Name': df.columns,
        'Data Type': df.dtypes,
        'Nullable': df.isnull().any()
    })
    
    return schema_summary