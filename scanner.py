# scanner.py
import re
import requests
import dns.resolver
import dns.exception  # BUG #2 DÜZELTİLDİ: dns.exception modülü import edildi
from colorama import Fore, Style
from config import FINGERPRINTS, CNAME_TARGETS, TIMEOUT, USER_AGENT
from translations import get_text

def is_valid_domain(domain: str) -> bool:
    pattern = r'^([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$'
    return bool(re.match(pattern, domain))

def get_subdomains(target: str, lang: str = "en") -> list:
    try:
        url = f"https://crt.sh?q=%25.{target}&output=json"
        headers = {"User-Agent": USER_AGENT}
        response = requests.get(url, timeout=15, headers=headers)
        response.raise_for_status()
        
        subs = set()
        data = response.json()
        for entry in data:
            for name in entry.get("name_value", "").split("\n"):
                name = name.strip().lower()
                if name.endswith(f".{target.lower()}") and "*" not in name:
                    subs.add(name)
        return sorted(list(subs))
    except requests.exceptions.RequestException:
        print(f"{Fore.RED}{get_text(lang, 'crt_error')}{Style.RESET_ALL}")
        return []
    except ValueError:
        print(f"{Fore.RED}{get_text(lang, 'json_error')}{Style.RESET_ALL}")
        return []

def check_takeover(subdomain: str) -> dict:
    try:
        answers = dns.resolver.resolve(subdomain, 'CNAME')
        for rdata in answers:
            target_cname = str(rdata.target).rstrip('.').lower()
            for service in CNAME_TARGETS:
                if service in target_cname:
                    return {
                        "subdomain": subdomain,
                        "service": service,
                        "status": "CNAME Mismatch (Dangling)",
                        "method": "DNS",
                        "severity": "HIGH"
                    }
    except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.resolver.NoNameservers, dns.exception.Timeout):
        pass

    try:
        url = f"https://{subdomain}"
        response = requests.get(url, timeout=TIMEOUT, allow_redirects=False, headers={"User-Agent": USER_AGENT})
        body = response.text.lower()
        
        for service, fingerprint in FINGERPRINTS.items():
            if fingerprint in body:
                return {
                    "subdomain": subdomain,
                    "service": service,
                    "status": response.status_code,
                    "method": "HTTP",
                    "severity": "MEDIUM"
                }
    except requests.exceptions.RequestException:
        pass
    
    return None