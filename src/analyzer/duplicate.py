import pandas as pd

def analyze_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze duplicates in a DataFrame.

    Parameters:
    df (pd.DataFrame): The input DataFrame to analyze.

    Returns:
    pd.DataFrame: A DataFrame containing the duplicate rows.
    """
    duplicates = df[df.duplicated(keep=False)]
    return duplicates