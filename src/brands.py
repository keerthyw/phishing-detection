from urllib.parse import urlparse

# brand name -> its real domains
BRANDS = {
    "paypal": ["paypal.com"], "amazon": ["amazon.com", "amazon.in"], "netflix": ["netflix.com"],
    "apple": ["apple.com", "icloud.com"], "sbi": ["sbi.co.in", "onlinesbi.sbi"],
    "hdfcbank": ["hdfcbank.com"], "instagram": ["instagram.com"], "microsoft": ["microsoft.com", "live.com"],
    "google": ["google.com"], "facebook": ["facebook.com"], "whatsapp": ["whatsapp.com"],
}

def edit_distance(a, b):
    # how many single-letter changes turn a into b (Levenshtein distance)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]

def is_swap(a, b):
    # True if b is a with two neighbouring letters swapped: paypal -> papyal
    diff = [i for i in range(len(a)) if len(a) == len(b) and a[i] != b[i]]
    return len(diff) == 2 and diff[1] == diff[0] + 1 and a[diff[0]] == b[diff[1]] and a[diff[1]] == b[diff[0]]

def impersonated_brand(url):
    host = urlparse(url).netloc.lower().split(":")[0]
    for brand, real_domains in BRANDS.items():
        if any(host == d or host.endswith("." + d) for d in real_domains):
            return None                                  # it IS the real site
        for part in host.replace("-", ".").split("."):
            if part.startswith(brand):
                return brand                             # paypalsupport.com, paypal.com.x.site
            max_typos = 2 if len(brand) >= 7 else 1     # longer names allow more typos
            if len(brand) >= 5 and (edit_distance(part, brand) <= max_typos or is_swap(brand, part)):
                return brand                             # papyal.com, amaz0n.com
    return None
