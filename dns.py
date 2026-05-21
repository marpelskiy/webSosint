import socket

def is_valid_domain(domain):
    try:
        socket.gethostbyname(domain)
        return True
    except:
        return False


def http_probe(domain):
    import requests

    for proto in ["https://", "http://"]:
        try:
            r = requests.get(proto + domain, timeout=5)
            return True
        except:
            pass

    return False
