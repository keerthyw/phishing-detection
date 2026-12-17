import ipaddress
from urllib.parse import urlparse   # splits a URL into parts

def have_at_sign(url):
    # Browsers ignore everything before "@", so phishers use it to hide the real site
    return 1 if "@" in url else 0

def url_depth(url):
    # how many folders deep: "/a/b/c" -> 3
    path = urlparse(url).path
    return len([p for p in path.split("/") if p != ""])
def url_length(url):
    # Phishing URLs are often long, to hide the suspicious part
    return 1 if len(url) >= 54 else 0

def prefix_suffix(url):
    # Real brands rarely use "-" in their domain; fakes like "paypal-secure.com" do
    domain = urlparse(url).netloc
    return 1 if "-" in domain else 0

def redirection(url):
    # "//" after "http://" (which ends at position 6 or 7) can send you to another site
    return 1 if url.rfind("//") > 7 else 0
def having_ip(url):
    # "http://192.168.0.1/login" uses a raw IP instead of a name: very suspicious
    domain = urlparse(url).netloc
    try:
        ipaddress.ip_address(domain)   # raises an error if it's not an IP
        return 1
    except ValueError:
        return 0

def https_in_domain(url):
    # "https-paypal.com" puts "https" in the NAME to look safe
    return 1 if "https" in urlparse(url).netloc else 0

SHORTENERS = {"bit.ly", "goo.gl", "tinyurl.com", "ow.ly", "t.co", "is.gd",
              "cutt.ly", "rb.gy", "shorturl.at", "tiny.cc"}

def tiny_url(url):
    # short links hide where you're really going
    domain = urlparse(url).netloc.lower().replace("www.", "")
    return 1 if domain in SHORTENERS else 0

def num_subdomains(url):
    # "login.secure.paypal.com.evil.ru" has lots of dots
    return urlparse(url).netloc.count(".")
def num_digits(url):
    # phishing URLs often contain random numbers, e.g. "u1047531.cp.host.ru"
    return sum(c.isdigit() for c in url)

def num_special_chars(url):
    # lots of ? = & % _ ~ + is a sign of tracking or obfuscation
    return sum(url.count(c) for c in "?=&%_~+")

SUSPICIOUS_WORDS = ["login", "signin", "verify", "account", "update", "secure",
                    "banking", "confirm", "password", "webscr", "wp-"]

def suspicious_words(url):
    # bait words phishers use to scare or lure you
    u = url.lower()
    return sum(1 for w in SUSPICIOUS_WORDS if w in u)
def extract_features(url):
    # Turn one URL into a row of numbers: name -> value
    return {
        "Have_IP": having_ip(url),
        "Have_At": have_at_sign(url),
        "URL_Length": url_length(url),
        "URL_Depth": url_depth(url),
        "Redirection": redirection(url),
        "https_Domain": https_in_domain(url),
        "TinyURL": tiny_url(url),
        "Prefix/Suffix": prefix_suffix(url),
        "Num_Subdomains": num_subdomains(url),
                "Num_Digits": num_digits(url),
        "Num_Special": num_special_chars(url),
        "Suspicious_Words": suspicious_words(url),
    }
if __name__ == "__main__":
    print(extract_features("https://www.google.com"))
    print(extract_features("http://192.168.0.1/https-paypal/login"))
    print(extract_features("https://bit.ly/3abc"))