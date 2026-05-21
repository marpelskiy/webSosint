def generate_dorks(fp, subs):
    domain = fp["domain"]
    tech = fp.get("tech", [])

    dorks = []

    # base surface
    dorks += [
        f'site:{domain} (api OR graphql OR swagger)',
        f'site:{domain} (login OR auth OR session)',
        f'site:{domain} "index of"',
    ]

    # subdomains
    for s in subs[:10]:
        dorks.append(f'site:{s} (admin OR api OR dashboard)')

    # tech-aware
    if "nextjs" in tech:
        dorks += [
            f'site:{domain} "_next/static"',
            f'site:{domain} "__NEXT_DATA__"',
        ]

    if "wordpress" in tech:
        dorks += [
            f'site:{domain} inurl:wp-admin',
        ]

    if "graphql" in tech:
        dorks += [
            f'site:{domain} "query" "mutation"',
        ]

    return list(set(dorks))
