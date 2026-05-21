import requests
import socket
from core.subdomains import get_subdomains  # ИМПОРТИРУЕМ ПРАВИЛЬНЫЙ ПОИСК
from core.wayback import get_wayback
from core.dorks import generate_dorks
from core.scoring import score
from core.fingerprint import fingerprint

def build_summary(domain):
    # Теперь этот лог будет выводиться прямо перед запуском продвинутого поиска
    print(f"[*] Initializing deep recon engine for target: {domain}")
    
    # 1. Запускаем фингерпринт
    fp = fingerprint(domain)
    
    # 2. Вызываем ПРАВИЛЬНУЮ функцию из core/subdomains.py (с брутом и HackerTarget)
    subs = get_subdomains(domain)
    
    # 3. Собираем архивные ссылки
    wb = get_wayback(domain)
    
    # 4. Генерируем дорки на основе собранных данных
    dorks = generate_dorks(fp, subs)
    
    # 5. Считаем скоринг рисков
    risk = score(subs, wb, dorks)
    
    # Краткие заметки по результатам
    notes = "Vulnerable surface found" if risk > 50 else "Attack surface looks standard"
    if len(subs) > 15:
        notes += " (Large infrastructure detected)"

    return {
        "fingerprint": fp,
        "subdomains": subs,
        "wayback": wb,
        "dorks": dorks,
        "risk": risk,
        "notes": notes
    }
