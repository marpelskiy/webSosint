import requests

def clean_wayback(urls):
    seen = set()
    clean = []
    for u in urls:
        if not u:
            continue
        u = u.strip().replace(":80/", "/")
        # Игнорируем бинарный мусор (картинки, шрифты), чтобы отчет был чистым
        if any(u.endswith(ext) for ext in [".png", ".jpg", ".jpeg", ".gif", ".woff", ".woff2", ".css"]):
            continue
        if u in seen:
            continue
        seen.add(u)
        clean.append(u)
    return clean

def get_wayback(domain):
    print("[*] Fetching archive URLs from Wayback Machine...")
    try:
        # Лимит увеличен до 500 для сбора массивных веток урлов
        url = f"http://web.archive.org/cdx/search/cdx?url=*.{domain}/*&output=json&limit=500"
        r = requests.get(url, timeout=15, headers={"User-Agent": "webSosint/1.0"})
        if r.ok:
            data = r.json()
            if len(data) > 1:
                raw_urls = [x[2] for x in data[1:]]
                cleaned = clean_wayback(raw_urls)
                return cleaned
        else:
            print(f"[-] Wayback Machine API returned status code {r.status_code}")
    except requests.exceptions.Timeout:
        print("[-] Wayback Machine timed out (too many entries for wildcard query)")
    except Exception as e:
        print(f"[-] Error querying Wayback: {e}")
    return []
