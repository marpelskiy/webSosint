import sys
from core.recon_engine import build_summary

LOGO = r"""
                __  _____            _       __ 
 _      _____  / /_ / ___/____  _____(_)___  / /_
| | /| / / _ \/ __ \\__ \/ __ \/ ___/ / __ \/ __/
| |/ |/ /  __/ /_/ /__/ / /_/ (__  ) / / / / /_  
|__/|__/\___/_.___/____/\____/____/_/_/ /_/\__/  
                                                 
"""

def print_report(domain, data):
    print("\n" + "=" * 50)
    print(f"TARGET REPORT: {domain.upper()}")
    print("=" * 50)

    print(f"\n[+] DETECTED TECHNOLOGIES:")
    techs = data["fingerprint"].get("tech", [])
    if techs:
        for t in techs:
            print(f" - {t}")
    else:
        print(" - None (or generic stack)")

    print(f"\n[+] DISCOVERED SUBDOMAINS ({len(data['subdomains'])}):")
    for s in data["subdomains"][:40]:  #  первые 40
        print(" -", s)
    if len(data["subdomains"]) > 40:
        print(f" ... and {len(data['subdomains']) - 40} more subdomains found.")

    print(f"\n[+] EXTRACTED WAYBACK ENDPOINTS ({len(data['wayback'])}):")
    for w in data["wayback"][:25]:  # Выводим первые 25
        print(" -", w)
    if len(data["wayback"]) > 25:
        print(f" ... and {len(data['wayback']) - 25} more historic URLs found.")

    print("\n[+] TARGET-SPECIFIC GOOGLE DORKS:")
    for d in data["dorks"][:12]:
        print(" -", d)

    print(f"\n[!] FINAL RISK SCORE: {data['risk']} / 100")
    print(f"[!] SYSTEM NOTES: {data['notes']}")
    print("\n" + "=" * 50 + "\n")


def run(domain):
    domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
    
    print(LOGO)
    
    data = build_summary(domain)
    
    print_report(domain, data)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(LOGO)
        print("Usage: python recon.py <domain>")
        print("Example: python recon.py github.com")
        sys.exit(1)

    run(sys.argv[1].strip())
