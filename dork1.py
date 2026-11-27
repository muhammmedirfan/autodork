#!/usr/bin/env python3
import sys
import time
import argparse

# --- Safe import with friendly error message ---
try:
    from googlesearch import search
except ImportError:
    print("\033[91m[-] Missing dependency: 'googlesearch'\033[0m")
    print("\033[93m[*] Install it with:\033[0m  pip3 install googlesearch-python")
    sys.exit(1)

# --- Terminal Colors ---
GREEN  = '\033[92m'
YELLOW = '\033[93m'
RED    = '\033[91m'
CYAN   = '\033[96m'
BLUE   = '\033[94m'
RESET  = '\033[0m'
BOLD   = '\033[1m'

# --- Banner ---
def print_banner():
    banner = r"""
    _        _             ___                       _           
   / \   _ __(_) ___  ___|_ _|_ __  _ __   ___ _ __(_)_ __   __ _ 
  / _ \ | '__| |/ _ \/ __|| || '_ \| '_ \ / _ \ '__| | '_ \ / _` |
 / ___ \| |  | |  __/\__ \| || | | | | | |  __/ |  | | | | | (_| |
/_/   \_\_|  |_|\___||___/___|_| |_|_| |_|\___|_|  |_|_| |_|\__, |
                                                            |___/ 
"""
    print(CYAN + banner + RESET)
    print(BLUE + "        [ Automated Google Dorking Recon Tool ]" + RESET)
    print(BLUE + "        " + "-" * 47 + RESET)

# --- Clean user input ---
def clean_target(raw):
    t = raw.lower().strip()
    for prefix in ("https://", "http://", "www."):
        if t.startswith(prefix):
            t = t[len(prefix):]
    return t.rstrip("/")

# --- Run a single dork query (Fixed for library compatibility) ---
def run_dork(dork_query, num_results=5):
    print(f"\n{YELLOW}[+] Dork: {dork_query}{RESET}")
    print(f"{YELLOW}{'-' * 60}{RESET}")
    found = []
    try:
        # Fix: Try 'num_results' first (googlesearch-python), fallback to 'num' (original googlesearch)
        try:
            urls = search(dork_query, num_results=num_results, pause=2.0)
        except TypeError:
            urls = search(dork_query, num=num_results, pause=2.0)
        
        for url in urls:
            print(f"  {GREEN}➔{RESET} {CYAN}{url}{RESET}")
            found.append(url)
    except Exception as e:
        print(f"  {RED}[-] Error (Google is likely rate-limiting your IP): {e}{RESET}")
    
    if not found:
        print(f"  {YELLOW}[*] No results found. (Google may be blocking automated requests){RESET}")
    return found

def main():
    parser = argparse.ArgumentParser(description="AutoDorking - Google Dork Automation Tool")
    parser.add_argument("target", help="Target domain or URL (e.g., example.com)")
    parser.add_argument("--results", type=int, default=3, help="Results per dork (default: 3)")
    parser.add_argument("--save", help="Save output to a text file")
    args = parser.parse_args()

    print_banner()

    target = clean_target(args.target)
    print(f"{GREEN}[*]{RESET} Target: {BOLD}{target}{RESET}")
    print(f"{GREEN}[*]{RESET} Scanning top dorks...\n")

    dorks = [
        f'site:{target} filetype:pdf',
        f'site:{target} intitle:"index of"',
        f'site:{target} inurl:admin',
        f'site:{target} filetype:log',
        f'site:{target} filetype:env',
        f'site:{target} "login" OR "password"',
        f'site:{target} inurl:wp-content OR inurl:wp-admin',
        f'site:{target} ext:sql OR ext:dbf OR ext:log'
    ]

    all_results = []
    for dork in dorks:
        urls = run_dork(dork, num_results=args.results)
        for u in urls:
            all_results.append({"dork": dork, "url": u})
        time.sleep(3)  # Pause to avoid immediate blocking

    if args.save:
        with open(args.save, "w") as f:
            f.write(f"AutoDorking Report | Target: {target}\n")
            f.write("=" * 60 + "\n\n")
            for r in all_results:
                f.write(f"[{r['dork']}]\n  {r['url']}\n\n")
        print(f"\n{GREEN}[+] Report saved to: {args.save}{RESET}")

    print(f"\n{GREEN}[+] Scan complete. Total findings: {len(all_results)}{RESET}")

if __name__ == "__main__":
    main()
