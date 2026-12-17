import pandas as pd
from features import extract_features   # reuse YOUR functions from Step 2
from urllib.parse import urlparse

# 1. Load just the URL column from each file
phish = pd.read_csv("data/online-valid.csv")["url"]
legit = pd.read_csv("data/benign_urls.csv", header=None)[0]

# 2. Remove repeats and pick 5000 random URLs from each
#    (random_state=42 makes the "random" pick the same every run)
phish = phish.drop_duplicates().sample(5000, random_state=42)
legit_all = legit.drop_duplicates()

# Make short homepage URLs from the same legitimate sites, e.g. https://pinterest.com
domains = legit_all.map(lambda u: urlparse(u).netloc.replace("www.", "")).drop_duplicates()
homepages = []
for d in domains:
    homepages += [f"https://{d}", f"https://www.{d}/", f"http://{d}/"]

# Still 5000 legit total: homepages + random long URLs
legit = pd.concat([legit_all.sample(5000 - len(homepages), random_state=42),
                   pd.Series(homepages)])

# 3. Turn every URL into a row of features + its label
rows = []
for url in phish:
    row = extract_features(url)
    row["URL"] = url
    row["Label"] = 1          # phishing
    rows.append(row)
for url in legit:
    row = extract_features(url)
    row["URL"] = url
    row["Label"] = 0          # legitimate
    rows.append(row)
    # 4. Make a table, shuffle the rows, save it
data = pd.DataFrame(rows)
data = data.sample(frac=1, random_state=42)   # frac=1 means shuffle all rows
data.to_csv("data/urldata.csv", index=False)

print("Saved", len(data), "rows")
print(data["Label"].value_counts())
print(data.head())
