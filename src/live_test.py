import csv
import os
import random
from collections import Counter
from datetime import date
import requests
from checker import check

# 1. Download today's list of live phishing URLs (free OpenPhish feed, plain text, one URL per line)
feed = requests.get("https://openphish.com/feed.txt", timeout=20).text.split()
print("Live phishing URLs in today's feed:", len(feed))

# 2. Check a random 100 (each domain-age lookup takes a moment)
random.seed(date.today().toordinal())
sample = random.sample(feed, min(100, len(feed)))
caught = 0
missed_reasons = Counter()
for url in sample:
    is_phish, prob, reason, feats = check(url)
    if is_phish:
        caught += 1
    else:
        missed_reasons[reason.split(" (")[0]] += 1    # which layer let it through?

rate = caught / len(sample)
print(f"Caught {caught}/{len(sample)} = {rate:.0%}")
print("Missed, and why:")
for reason, n in missed_reasons.most_common(5):
    print(f"  {n:3d}  {reason}")

# 3. Add today's score to a history file, so you can watch it change week by week
new_file = not os.path.exists("data/live_history.csv")
with open("data/live_history.csv", "a", newline="") as f:
    w = csv.writer(f)
    if new_file:
        w.writerow(["date", "checked", "caught", "rate"])
    w.writerow([date.today().isoformat(), len(sample), caught, round(rate, 3)])
print("Saved to data/live_history.csv")
