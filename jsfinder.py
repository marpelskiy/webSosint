import requests
import re

def js_find(domain):
    try:
        r = requests.get(f"https://{domain}", timeout=6)
    except:
        return []

    js_urls = re.findall(r'https?://[^"\']+\.js', r.text)

    endpoints = set()

    for js in js_urls[:5]:
        try:
            j = requests.get(js, timeout=6).text
            found = re.findall(r'["\'](/api/[^"\']+)["\']', j)
            endpoints.update(found)
        except:
            pass

    return list(endpoints)
