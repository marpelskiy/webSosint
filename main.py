from core.dns import is_valid_domain, http_probe
from core.fingerprint import fingerprint
from core.subdomains import get_subdomains
from core.wayback import get_wayback
from core.jsfinder import js_find
from core.dorks import generate_dorks
from core.scoring import score

def run(domain):

    print(f"\n[+] Target: {domain}")

    # === validation layer ===
    if not is_valid_domain(domain):
        print("[-] Invalid domain (DNS fail)")
        return

    if not http_probe(domain):
        print("[-] Domain not reachable (HTTP fail)")
        return

    # === recon pipeline ===
    fp = fingerprint(domain)
    subs = get_subdomains(domain)
    endpoints = js_find(domain)
    history = get_wayback(domain)

    dorks = generate_dorks(fp, subs)
    risk = score(subs, history, dorks)

    # === output ===
    print("\n[+] TECH:", fp.get("tech", []))
    print("[+] SUBDOMAINS:", len(subs))
    print("[+] JS ENDPOINTS:", len(endpoints))
    print("[+] WAYBACK:", len(history))
    print("[+] RISK SCORE:", risk)

    print("\n[+] GENERATED DORKS:\n")

    for d in dorks:
        print(" -", d)

if __name__ == "__main__":
    run(input("Target: ").strip())
