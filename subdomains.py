import socket
import requests
from concurrent.futures import ThreadPoolExecutor

COMMON_SUBDOMAINS = [
    "www", "api", "dev", "test", "mail", "admin", "staging", "beta", "portal",
    "old", "new", "secure", "vpn", "git", "gitlab", "jenkins", "prod", "stage",
    "db", "database", "mysql", "postgres", "redis", "elastic", "log", "logging",
    "grafana", "prometheus", "sentry", "status", "monitor", "monitoring", "cdn",
    "static", "assets", "images", "media", "shop", "store", "app", "apps",
    "auth", "login", "sso", "identity", "oauth", "docs", "documentation",
    "api-docs", "swagger", "internal", "intranet", "corp", "staff", "private"
]

BAD_INDICATORS = [
    "не настроен",
    "адресная запись домена ссылается на наш сервер",
    "этот сайт не обслуживается",
    "добавили сайт в панель управления",
    "site is not configured",
    "default route"
]

def check_subdomain_is_real(sub):
    """
    Проверяет, реальный ли это поддомен или ложная заглушка Wildcard DNS
    """
    try:
        # 1. Проверяем, резолвится ли IP вообще
        ip = socket.gethostbyname(sub)
        
        # 2. Делаем быстрый HTTP запрос, чтобы проверить контент
        for proto in ["http://", "https://"]:
            try:
                r = requests.get(f"{proto}{sub}", timeout=3, allow_redirects=True, headers={"User-Agent": "webSosint/1.0"})
                html_content = r.text.lower()
                
                # Если на странице нашли текст заглушки — это ложный поддомен
                if any(indicator in html_content for indicator in BAD_INDICATORS):
                    return None
                    
                # Если всё ок и это не заглушка, возвращаем поддомен
                return sub
            except requests.RequestException:
                continue
                
        # Если IP есть, но порты 80/443 закрыты — оставляем для пассивного OSINT
        return sub
    except:
        return None

def fetch_crt_sh(domain):
    subs = set()
    try:
        url = f"https://crt.sh/?q=%25.{domain}&output=json"
        r = requests.get(url, timeout=10, headers={"User-Agent": "webSosint/1.0"})
        if r.ok:
            data = r.json()
            for item in data:
                name = item.get("name_value", "")
                for s in name.split("\n"):
                    s = s.strip().lower()
                    if domain in s and not s.startswith("*."):
                        subs.add(s)
    except:
        pass
    return subs

def fetch_hackertarget(domain):
    subs = set()
    try:
        url = f"https://api.hackertarget.com/hostsearch/?q={domain}"
        r = requests.get(url, timeout=8, headers={"User-Agent": "webSosint/1.0"})
        if r.ok and "error" not in r.text.lower():
            for line in r.text.split("\n"):
                if "," in line:
                    s = line.split(",")[0].strip().lower()
                    if domain in s:
                        subs.add(s)
    except:
        pass
    return subs

def get_subdomains(domain):
    print("[*] Launching subdomains passive discovery...")
    raw_subs = set([domain])
    
    # Собираем сырые данные из API
    raw_subs.update(fetch_crt_sh(domain))
    raw_subs.update(fetch_hackertarget(domain))
    
    # Добавляем варианты для брутфорса
    for w in COMMON_SUBDOMAINS:
        raw_subs.add(f"{w}.{domain}")
    
    print(f"[*] Found {len(raw_subs)} potential targets. Filtering wildcards and hosting dead-pages...")
    
    # Фильтруем весь этот список в 20 потоков, отсекая заглушки хостинга
    valid_subs = set()
    with ThreadPoolExecutor(max_workers=20) as executor:
        results = executor.map(check_subdomain_is_real, raw_subs)
        for res in results:
            if res:
                valid_subs.add(res)
                
    return sorted(list(valid_subs))
