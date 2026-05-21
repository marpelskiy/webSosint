import requests

def fingerprint(domain):
    try:
        r = requests.get(f"https://{domain}", timeout=6)
    except:
        return {"domain": domain, "tech": []}

    html = r.text.lower()
    headers = dict(r.headers)

    tech = []

    if "_next/static" in html:
        tech.append("nextjs")

    if "wp-content" in html:
        tech.append("wordpress")

    if "graphql" in html:
        tech.append("graphql")

    if "swagger" in html or "openapi" in html:
        tech.append("api-docs")

    if "laravel" in html or "csrf-token" in html:
        tech.append("laravel")

    # CDN/WAF signals
    server = headers.get("Server", "").lower()

    if "cloudflare" in server:
        tech.append("cloudflare")

    if "akamai" in server:
        tech.append("akamai")

    return {
        "domain": domain,
        "headers": headers,
        "tech": tech
    }
