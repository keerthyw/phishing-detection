from datetime import datetime, timezone
from urllib.parse import urlparse
import requests

def registered_domain(url):
    # "login.secure.example.com" -> "example.com", "shop.example.co.in" -> "example.co.in"
    labels = urlparse(url).netloc.lower().split(":")[0].split(".")
    # two-part endings like .co.in, .com.au need 3 labels
    if len(labels) >= 3 and labels[-2] in ("co", "com", "org", "net", "ac", "gov", "edu"):
        return ".".join(labels[-3:])
    return ".".join(labels[-2:])

def domain_age_days(url):
    """Days since the domain was registered, or None if it can't be found."""
    domain = registered_domain(url)
    try:
        # RDAP is the modern, JSON version of WHOIS; rdap.org forwards to the right registry
        r = requests.get(f"https://rdap.org/domain/{domain}", timeout=8)
        if r.status_code != 200:
            return None
        for event in r.json().get("events", []):
            if event.get("eventAction") == "registration":
                created = datetime.fromisoformat(event["eventDate"].replace("Z", "+00:00"))
                return (datetime.now(timezone.utc) - created).days
    except (requests.RequestException, ValueError):
        pass
    return None

if __name__ == "__main__":
    for u in ["https://www.google.com", "https://www.bershka.com", "https://storehub.xyz/"]:
        print(u, domain_age_days(u))
