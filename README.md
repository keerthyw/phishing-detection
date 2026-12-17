# Phishing Website Detection with Machine Learning

A tool that checks a URL and says whether it looks like a phishing site. It mixes a trained machine learning model with three security checks, and it was tested on live phishing attacks.

## How it works

Every URL goes through four layers, in this order:

1. **Brand impersonation**: catches look-alike domains such as `paypa1.com` or `amazon-login.xyz` using edit distance and letter-swap checks.
2. **Reputation**: domains in the top 200,000 sites (Cisco Umbrella list) are trusted. Free hosting and URL shorteners (firebase, weebly, bit.ly, and others) are never trusted, because attackers abuse them.
3. **Machine learning model**: a Random Forest trained on 12 features taken from the URL text.
4. **Domain age**: uses RDAP to look up when the domain was registered. New domains are a strong phishing signal.

## Features used by the model

IP address in URL, `@` symbol, URL length, URL depth, `//` redirection, "https" inside the domain, URL shorteners, `-` in the domain, number of subdomains, number of digits, number of special characters, and suspicious words (login, verify, secure, and so on).

## Results

Dataset: 5,000 phishing URLs (PhishTank) and 5,000 legitimate URLs (UNB ISCX-URL-2016 plus real homepages), split 80/20.

| Model | Accuracy |
|---|---|
| Random Forest | 91.7% |
| XGBoost | 91.5% |
| MLP (neural network) | 90.3% |
| Decision Tree | 89.9% |
| Logistic Regression | 82.3% |

On live phishing URLs from the OpenPhish feed, the full layered checker caught **81 out of 100**.

## Project structure

```
data/      datasets and the top-sites list
models/    the saved model (phishing_model.joblib)
src/
  features.py       extracts the 12 URL features
  build_dataset.py  builds the balanced dataset
  train.py          trains 5 models and saves the best one
  brands.py         brand impersonation check
  domain_age.py     domain age lookup with RDAP
  checker.py        the full layered checker
  predict.py        command line checker
  app.py            Streamlit web app
  attack.py         adversarial tests against the checker
  live_test.py      test on live phishing URLs from OpenPhish
```

## How to run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python src/build_dataset.py   # build the dataset
python src/train.py           # train the models
streamlit run src/app.py      # open the web app
```

On a Mac, XGBoost also needs `brew install libomp`.

## Limitations

- An old, real website that has been hacked can still pass the checks.
- Very short brand names (like "sbi") are hard to match without false alarms.
- The model only looks at the URL text, not the page content.
- Phishing changes over time, so the model needs retraining on fresh data.

## Disclaimer

Built as a student learning project. Do not rely on it as your only protection against phishing.
