import pandas as pd
from analyzer import analyze_schema, analyze_missing, analyze_duplicates
from models.profile import ProfileReport

class Profiler:
    def __init__(self):
        pass
    @staticmethod
    def profile_csv(path):
        df = pd.read_csv(path)
        schema = analyze_schema(df)
        missing = analyze_missing(df)
        duplicates = analyze_duplicates(df)

        return ProfileReport(schema=schema, missing=missing, duplicates=duplicates)