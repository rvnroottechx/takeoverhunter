# main.py
import sys
import time
import os
import json
from datetime import datetime
from colorama import Fore, Style, init
from scanner import is_valid_domain, get_subdomains, check_takeover
from config import MAX_WORKERS
from translations import get_text

init(autoreset=True)

CURRENT_LANG = "en"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def typewriter_effect(text, color=Fore.GREEN, type_delay=0.03, delete_delay=0.015):
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(type_delay)
    
    time.sleep(1.2)
    
    for _ in range(len(text)):
        sys.stdout.write('\b \b')
        sys.stdout.flush()
        time.sleep(delete_delay)
    
    sys.stdout.write('\r' + ' ' * max(80, len(text)) + '\r')
    sys.stdout.flush()
    sys.stdout.write(Style.RESET_ALL)
    sys.stdout.flush()

def print_banner():
    clear_screen()
    banner = [
        "  ██▀███   ▄▄▄       ██▀███   ▒█████   ███▄    █   ██████ ",
        " ▓██ ▒ ██▒▒████▄    ▓██ ▒ ██▒▒██▒  ██▒ ██ ▀█   █ ▒██    ▒ ",
        " ▓██ ░▄█ ▒▒██  ▀█▄  ▓██ ░▄█ ▒▒██░  ██▒▓██  ▀█ ██▒░ ▓██▄   ",
        " ▒██▀▀█▄  ░██▄▄▄▄██ ▒██▀▀█▄  ▒██   ██░▓██▒  ▐▌██▒  ▒   ██▒",
        " ░██▓ ▒██▒ ▓█   ▓██▒░██▓ ▒██▒░ ████▓▒░▒██░   ▓██░▒██████▒▒",
        " ░ ▒▓ ░▒▓░ ▒▒   ▓▒█░░ ▒▓ ░▒▓░░ ▒░▒░▒░ ░ ▒░   ▒ ▒ ▒ ▒▓▒ ▒ ░",
        "   ░▒ ░ ▒░  ▒   ▒▒ ░  ░▒ ░ ▒░  ░ ▒ ▒░ ░ ░░   ░ ▒░░ ░▒  ░ ░",
        "   ░░   ░   ░   ▒     ░░   ░ ░ ░ ░ ▒     ░   ░ ░ ░  ░  ░  ",
        "    ░           ░  ░   ░         ░ ░           ░       ░  "
    ]
    for line in banner:
        print(f"{Fore.GREEN}{Style.DIM}{line}{Style.RESET_ALL}")
    print(f"\n{Fore.GREEN}{get_text(CURRENT_LANG, 'banner_title')}{Style.RESET_ALL}\n")

def get_custom_input(prompt_text):
    """BUG #1 DÜZELTİLDİ: Artık prompt_text parametresini kullanıyor."""
    sys.stdout.write(f"{Fore.GREEN}roottechx@sec:0x0a0a0f$ {Style.RESET_ALL}{prompt_text}: ")
    sys.stdout.flush()
    return input("").strip()

def select_language():
    global CURRENT_LANG
    while True:
        lang = get_custom_input(get_text("en", "lang_prompt"))
        if lang.lower() in ['tr', 'en']:
            CURRENT_LANG = lang.lower()
            break
        print(f"{Fore.YELLOW}{get_text('en', 'invalid_lang')}{Style.RESET_ALL}")

def main():
    global CURRENT_LANG
    
    print_banner()
    select_language()
    print_banner()
    
    warning_msg = get_text(CURRENT_LANG, "warning_msg")
    typewriter_effect(warning_msg, color=Fore.RED + Style.BRIGHT)
    
    consent_valid = ['e', 'evet'] if CURRENT_LANG == 'tr' else ['y', 'yes']
    decline_valid = ['h', 'hayır'] if CURRENT_LANG == 'tr' else ['n', 'no']
    
    while True:
        consent = get_custom_input(get_text(CURRENT_LANG, "consent_prompt"))
        if consent.lower() in consent_valid:
            break
        elif consent.lower() in decline_valid:
            print(f"\n{Fore.RED}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'cancelled')}{Style.RESET_ALL}")
            time.sleep(1)
            sys.exit(0)
        else:
            print(f"{Fore.YELLOW}{get_text(CURRENT_LANG, 'invalid_consent')}{Style.RESET_ALL}")

    while True:
        target = get_custom_input(get_text(CURRENT_LANG, "target_prompt"))
        target = target.replace("https://", "").replace("http://", "").strip("/")
        
        if not target:
            print(f"{Fore.YELLOW}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'empty_domain')}{Style.RESET_ALL}")
            continue
            
        if not is_valid_domain(target):
            print(f"{Fore.RED}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'invalid_domain')}{Style.RESET_ALL}")
            continue
            
        break

    print(f"\n{Fore.GREEN}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'target_validated')}: {target}{Style.RESET_ALL}")
    
    scan_msg = get_text(CURRENT_LANG, "scanning_msg").format(target=target)
    typewriter_effect(scan_msg, color=Fore.CYAN)
    
    subs = get_subdomains(target, CURRENT_LANG)
    if not subs:
        print(f"{Fore.RED}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'no_subdomains')}{Style.RESET_ALL}")
        sys.exit(1)

    print(f"{Fore.GREEN}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'subdomains_found').format(count=len(subs))}{Style.RESET_ALL}")
    
    start_scan = get_custom_input(get_text(CURRENT_LANG, "start_scan_prompt"))
    start_valid = ['e', 'evet'] if CURRENT_LANG == 'tr' else ['y', 'yes']
    
    if start_scan.lower() not in start_valid:
        print(f"{Fore.YELLOW}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'scan_cancelled')}{Style.RESET_ALL}")
        sys.exit(0)

    print(f"\n{Fore.GREEN}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'scan_starting')}{Style.RESET_ALL}")
    print("-" * 80)
    
    vulnerabilities = []
    from concurrent.futures import ThreadPoolExecutor, as_completed
    
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_to_sub = {executor.submit(check_takeover, sub): sub for sub in subs}
        for future in as_completed(future_to_sub):
            sub = future_to_sub[future]
            try:
                result = future.result()
                if result:
                    vulnerabilities.append(result)
                    method_color = Fore.YELLOW if result['method'] == 'DNS' else Fore.WHITE
                    print(f"{Fore.RED}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'risk_detected')}: {result['subdomain']:<35} -> {result['service']:<15} ({method_color}{result['method']}{Fore.RED}){Style.RESET_ALL}")
            except Exception:
                pass

    print("-" * 80)
    print(f"{Fore.GREEN}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'scan_completed')}{Style.RESET_ALL}")
    
    if vulnerabilities:
        print(f"\n{Fore.RED}{get_text(CURRENT_LANG, 'total_vulns').format(count=len(vulnerabilities))}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{get_text(CURRENT_LANG, 'header_subdomain'):<40} | {get_text(CURRENT_LANG, 'header_service'):<20} | {get_text(CURRENT_LANG, 'header_method')}{Style.RESET_ALL}")
        print("-" * 80)
        for vuln in vulnerabilities:
            method_color = Fore.YELLOW if vuln['method'] == 'DNS' else Fore.WHITE
            print(f"{Fore.RED}{vuln['subdomain']:<40} | {vuln['service']:<20} | {method_color}{vuln['method']}{Style.RESET_ALL}")
    else:
        print(f"\n{Fore.GREEN}{get_text(CURRENT_LANG, 'no_vulns')}{Style.RESET_ALL}")
    
    if vulnerabilities:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"roottechx_report_{target.replace('.', '_')}_{timestamp}.json"
        report_data = {
            "target": target,
            "language": CURRENT_LANG,
            "timestamp": datetime.now().isoformat(),
            "scanner_version": "5.0-SAAS",
            "total_subdomains_scanned": len(subs),
            "vulnerabilities_found": len(vulnerabilities),
            "results": vulnerabilities
        }
        with open(report_file, "w", encoding="utf-8") as f:
            json.dump(report_data, f, indent=4, ensure_ascii=False)
        print(f"\n{Fore.YELLOW}{get_text(CURRENT_LANG, 'report_saved')}: {report_file}{Style.RESET_ALL}")

    print(f"\n{Fore.GREEN}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'session_ended')}{Style.RESET_ALL}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.RED}roottechx@sec:0x0a0a0f$ {get_text(CURRENT_LANG, 'interrupted')}{Style.RESET_ALL}")
        sys.exit(0)