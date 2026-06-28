import pandas as pd

from src.analyzer import (
    analyze_schema,
    analyze_missing,
    analyze_duplicates
)

from src.models.profile import ProfileReport


class Profiler:
    def __init__(self):
        pass

    @staticmethod
    def profile_csv(path):
        df = pd.read_csv(path)

        schema = analyze_schema(df)
        missing = analyze_missing(df)
        duplicates = analyze_duplicates(df)

        return ProfileReport(
            dataset_name=path,
            rows=df.shape[0],
            columns=df.shape[1],
            schema=schema,
            missing=missing,
            duplicates=duplicates,
            statistics=df.describe(include='all').to_dict(),
            uniqueness=[df[col].nunique() for col in df.columns],
            findings=[],
            validation_rules=[]
        )