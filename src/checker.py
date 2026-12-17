import csv
from urllib.parse import urlparse
import joblib
import pandas as pd
from features import extract_features
from brands import impersonated_brand
from domain_age import domain_age_days

# Layer 1: the 200,000 most popular domains (Cisco Umbrella list)
TOP_SITES = set()
with open("data/top-sites.csv") as f:
    for rank, domain in csv.reader(f):
        if int(rank) <= 200000:
            TOP_SITES.add(domain.lower())

# Free hosting services: popular, but anyone can put a phishing page on them
FREE_HOSTS = {"googleapis.com", "firebaseapp.com", "web.app", "weebly.com", "wixsite.com",
              "blogspot.com", "000webhostapp.com", "github.io", "glitch.me", "netlify.app",
              "vercel.app", "pages.dev", "bit.ly", "tinyurl.com", "t.co", "cutt.ly", "rb.gy", "is.gd", "ow.ly", "shorturl.at", "sites.google.com", "forms.gle", "ngrok.io"}

def trusted_domain(url):
    labels = urlparse(url).netloc.lower().split(":")[0].split(".")
    # every ending of the host: a.b.com, b.com
    endings = [".".join(labels[i:]) for i in range(len(labels) - 1)]
    if any(e in FREE_HOSTS for e in endings):
        return None                          # free hosting: never trust
    for e in endings:
        if e in TOP_SITES:
            return e
    return None

# Layer 2: the machine learning model
model = joblib.load("models/phishing_model.joblib")

def check(url):
    """Returns (is_phishing, probability, reason, features)."""
    feats = extract_features(url)
    brand = impersonated_brand(url)
    if brand:
        return True, 1.0, f"pretends to be {brand} but is not {brand}'s real domain", feats
    domain = trusted_domain(url)
    if domain:
        return False, 0.0, f"{domain} is a well-known site", feats
    prob = model.predict_proba(pd.DataFrame([feats]))[0][1]
    if prob < 0.5:
        return False, prob, "machine learning model", feats

    # Layer 3: the model is suspicious, so look up how old the domain is
    age = domain_age_days(url)
    if age is None:
        return True, prob, "model suspicious, domain age unknown", feats
    if age < 90:
        return True, prob, f"model suspicious AND domain is only {age} days old", feats
    if age > 365:
        return False, prob, f"domain is {age // 365} years old (but old sites can be hacked)", feats
    return True, prob, f"model suspicious, domain is {age} days old", feats
