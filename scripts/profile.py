import sys
import pandas as pd

if len(sys.argv) != 2:
    print("Usage:")
    print("python scripts/profile.py <csv_path>")
    sys.exit(1)

csv_path = sys.argv[1]

df = pd.read_csv(csv_path)

print(df.head())