import pandas as pd   # pandas reads tables (CSV files) into "DataFrames"

# Phishing URLs: this file has a header row, so pandas uses the first line as column names
phish = pd.read_csv("data/online-valid.csv")
print("Phishing rows:", len(phish))
print(phish.head())          # head() shows the first 5 rows
print(phish["url"].head())   # just the url column
# Legitimate URLs: no header row, so tell pandas with header=None
legit = pd.read_csv("data/benign_urls.csv", header=None)
print("Legit rows:", len(legit))
print(legit[0].head())   # the only column is named 0