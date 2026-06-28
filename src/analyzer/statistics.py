import pandas as pd
def analyze_statistics(df):
    """
    Analyze the statistics of the given DataFrame.

    Parameters:
    df (pandas.DataFrame): The DataFrame to analyze.

}
    """
    statistics = {}
    for column in df.columns:
        if pd.api.types.is_numeric_dtype(df[column]):
            statistics[column] = {
                "min": df[column].min(),
                "max": df[column].max(),
                "mean": df[column].mean(),
                "std": df[column].std(),
                "median": df[column].median(),
                "count": df[column].count()
            }
    return statistics