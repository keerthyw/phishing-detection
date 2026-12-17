import random
from checker import check

random.seed(42)
BRANDS = ["paypal", "amazon", "netflix", "apple", "sbi", "hdfcbank", "instagram", "microsoft"]
WORDS = ["login", "verify", "secure", "account", "update", "support", "billing"]
TLDS = ["com", "net", "xyz", "info", "co", "online", "site"]

def plain_brand():      # paypalsupport.com  (no dash, no digits)
    return f"https://{random.choice(BRANDS)}{random.choice(WORDS)}.{random.choice(TLDS)}/"

def subdomain():        # paypal.com.verify.xyz
    return f"https://{random.choice(BRANDS)}.com.{random.choice(WORDS)}.{random.choice(TLDS)}/"

def typo():             # paypal -> papyal
    b = random.choice(BRANDS)
    i = random.randrange(len(b) - 1)
    b = b[:i] + b[i + 1] + b[i] + b[i + 2:]
    return f"https://www.{b}.com/"

def small_real_site():  # NOT phishing: a normal small business
    return f"https://www.{random.choice(['sharma','iyer','lotus','royal'])}{random.choice(['bakery','dental','travels'])}.in/{random.choice(['about','contact'])}"

ATTACKS = {"brand + word": plain_brand, "brand as subdomain": subdomain,
           "typosquat": typo, "small REAL site (should pass)": small_real_site}

for name, make in ATTACKS.items():
    urls = [make() for _ in range(50)]
    flagged = sum(check(u)[0] for u in urls)
    print(f"{name:32s} flagged as phishing: {flagged}/50")