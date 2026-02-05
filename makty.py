#!/usr/bin/env python3
import re, requests, time, sys, json, socket, csv, threading, os
from bs4 import BeautifulSoup
from urllib.parse import quote_plus, urljoin, urlparse, parse_qs
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
import dns.resolver

class Colors:
    RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, WHITE, RESET, BOLD = '\033[91m', '\033[92m', '\033[93m', '\033[94m', '\033[95m', '\033[96m', '\033[97m', '\033[0m', '\033[1m'

def banner():
    print(f"{Colors.CYAN}{Colors.BOLD}\n╔═══════════════════════════════════════════╗\n║      MAKTY ULTIMATE v4.0 🔥               ║\n║   The Best Email Scraper Ever Created    ║\n║   Hidden URLs | Forms | Auto-Reports     ║\n╚═══════════════════════════════════════════╝{Colors.RESET}\n")

stats = {'total': 0, 'valid': 0, 'invalid': 0, 'sources': {}, 'forms': 0, 'hidden_urls': 0}
report_dir = os.path.expanduser('~/makty_reports')
os.makedirs(report_dir, exist_ok=True)

def extract_emails(text):
    patterns = [r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', r'[a-zA-Z0-9._%+-]+\s*\[\s*at\s*\]\s*[a-zA-Z0-9.-]+\s*\[\s*dot\s*\]\s*[a-zA-Z]{2,}', r'mailto:([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})']
    emails = set()
    for p in patterns:
        for e in re.findall(p, text, re.I):
            clean = e.replace('[at]', '@').replace('[dot]', '.').replace(' ', '').lower()
            if '@' in clean and '.' in clean and len(clean) > 5:
                emails.add(clean)
    return list(emails)

def extract_phones(text):
    patterns = [r'\+?\d{1,3}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}', r'\(\d{3}\)\s*\d{3}-\d{4}']
    phones = set()
    for p in patterns:
        phones.update(re.findall(p, text))
    return list(phones)

def extract_hidden_urls(soup, base_url):
    hidden = set()
    for tag in soup.find_all(['a', 'link', 'script', 'iframe', 'embed', 'object']):
        for attr in ['href', 'src', 'data', 'action']:
            if tag.has_attr(attr):
                url = urljoin(base_url, tag[attr])
                if url.startswith('http'):
                    hidden.add(url)
    for tag in soup.find_all(string=re.compile(r'https?://')):
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', str(tag))
        hidden.update(urls)
    stats['hidden_urls'] += len(hidden)
    return list(hidden)

def extract_form_data(soup, url):
    forms_data = []
    for form in soup.find_all('form'):
        form_info = {'action': urljoin(url, form.get('action', '')), 'method': form.get('method', 'get'), 'inputs': []}
        for inp in form.find_all(['input', 'textarea']):
            input_data = {'name': inp.get('name', ''), 'type': inp.get('type', 'text'), 'value': inp.get('value', '')}
            form_info['inputs'].append(input_data)
            if 'email' in inp.get('name', '').lower() or 'email' in inp.get('type', '').lower():
                email_val = inp.get('value', '')
                if '@' in email_val:
                    stats['forms'] += 1
        forms_data.append(form_info)
    return forms_data

def validate_email_mx(email):
    try:
        domain = email.split('@')[1]
        dns.resolver.resolve(domain, 'MX')
        return True
    except:
        return False

def validate_email_format(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def is_disposable(email):
    disposable = ['tempmail', 'guerrillamail', '10minutemail', 'throwaway', 'mailinator', 'trashmail']
    return any(d in email.lower() for d in disposable)

def is_role_based(email):
    roles = ['info@', 'admin@', 'support@', 'sales@', 'contact@', 'help@', 'noreply@']
    return any(email.lower().startswith(r) for r in roles)

def validate_emails(emails):
    validated = {'valid': [], 'invalid': [], 'disposable': [], 'role_based': []}
    print(f"{Colors.YELLOW}[*] Validating {len(emails)} emails...{Colors.RESET}")
    for email in emails:
        if not validate_email_format(email):
            validated['invalid'].append(email)
        elif is_disposable(email):
            validated['disposable'].append(email)
        elif is_role_based(email):
            validated['role_based'].append(email)
        elif validate_email_mx(email):
            validated['valid'].append(email)
            stats['valid'] += 1
        else:
            validated['invalid'].append(email)
            stats['invalid'] += 1
    print(f"{Colors.GREEN}[✓] Valid: {len(validated['valid'])} | Invalid: {len(validated['invalid'])}{Colors.RESET}")
    return validated

def scrape_page_ultimate(url, session):
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36', 'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'}
        r = session.get(url, headers=headers, timeout=15, allow_redirects=True)
        soup = BeautifulSoup(r.text, 'html.parser')
        emails, phones = set(), set()
        emails.update(extract_emails(r.text))
        phones.update(extract_phones(r.text))
        for tag in soup.find_all(['script', 'noscript', 'style', 'meta', 'input', 'textarea', 'comment']):
            emails.update(extract_emails(str(tag)))
            phones.update(extract_phones(str(tag)))
        for attr in ['href', 'src', 'data-email', 'content', 'value', 'placeholder']:
            for tag in soup.find_all(attrs={attr: True}):
                emails.update(extract_emails(tag.get(attr, '')))
        hidden_urls = extract_hidden_urls(soup, url)
        forms = extract_form_data(soup, url)
        for form in forms:
            for inp in form['inputs']:
                emails.update(extract_emails(inp.get('value', '')))
        return list(emails), list(phones), soup, hidden_urls, forms
    except:
        return [], [], None, [], []

def subdomain_enum_fast(domain):
    subs = set()
    wordlist = ['www', 'mail', 'ftp', 'admin', 'webmail', 'smtp', 'pop', 'ns1', 'ns2', 'cpanel', 'webdisk', 'server', 'host', 'support', 'dev', 'web', 'api', 'blog', 'shop', 'forum', 'test', 'portal', 'secure', 'vpn', 'mx', 'email', 'cloud', 'remote', 'help', 'cdn', 'media', 'static', 'mobile', 'app']
    def check_sub(sub):
        try:
            socket.gethostbyname(f"{sub}.{domain}")
            return f"{sub}.{domain}"
        except:
            return None
    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = [executor.submit(check_sub, sub) for sub in wordlist]
        for future in as_completed(futures):
            result = future.result()
            if result:
                subs.add(result)
                print(f"{Colors.GREEN}[+] {result}{Colors.RESET}")
    try:
        r = requests.get(f"https://crt.sh/?q=%.{domain}&output=json", timeout=10)
        for entry in r.json():
            name = entry.get('name_value', '').replace('*.', '')
            if name and domain in name:
                subs.add(name)
    except:
        pass
    return list(subs)

def wayback_search(domain):
    print(f"{Colors.YELLOW}[*] Searching Wayback Machine...{Colors.RESET}")
    emails = set()
    try:
        url = f"https://web.archive.org/cdx/search/cdx?url=*.{domain}/*&output=json&fl=original&collapse=urlkey&limit=100"
        r = requests.get(url, timeout=15)
        data = r.json()
        for item in data[1:20]:
            try:
                archived = requests.get(item[0], timeout=10)
                emails.update(extract_emails(archived.text))
            except:
                pass
    except:
        pass
    print(f"{Colors.GREEN}[+] Wayback found {len(emails)} emails{Colors.RESET}")
    return list(emails)

def github_search(domain):
    print(f"{Colors.YELLOW}[*] Searching GitHub...{Colors.RESET}")
    emails = set()
    try:
        url = f"https://api.github.com/search/code?q={domain}+%40{domain}"
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            for item in r.json().get('items', [])[:10]:
                try:
                    content_url = item.get('url')
                    content = requests.get(content_url, timeout=10).json()
                    emails.update(extract_emails(content.get('content', '')))
                except:
                    pass
    except:
        pass
    print(f"{Colors.GREEN}[+] GitHub found {len(emails)} emails{Colors.RESET}")
    return list(emails)

def bing_search(query):
    print(f"{Colors.YELLOW}[*] Searching Bing...{Colors.RESET}")
    emails = set()
    try:
        url = f"https://www.bing.com/search?q={quote_plus(query)}"
        r = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
        emails.update(extract_emails(r.text))
    except:
        pass
    print(f"{Colors.GREEN}[+] Bing found {len(emails)} emails{Colors.RESET}")
    return list(emails)

def generate_email_patterns(names, domain):
    patterns = []
    for name in names:
        parts = name.lower().split()
        if len(parts) >= 2:
            f, l = parts[0], parts[-1]
            patterns.extend([f"{f}@{domain}", f"{l}@{domain}", f"{f}.{l}@{domain}", f"{f[0]}{l}@{domain}", f"{f}{l[0]}@{domain}", f"{f}_{l}@{domain}"])
    return list(set(patterns))

def domain_scraper_threaded(domain, depth=2):
    session = requests.Session()
    all_emails, all_phones, all_hidden, all_forms, visited = set(), set(), set(), [], set()
    to_visit = [f"https://{domain}", f"http://{domain}"] + [f"https://{domain}{p}" for p in ['/contact', '/about', '/team', '/staff', '/people', '/careers', '/jobs']]
    print(f"{Colors.YELLOW}[*] Multi-threaded scraping with hidden URL detection: {domain}{Colors.RESET}\n")
    def scrape_url(url):
        if url in visited:
            return [], [], [], []
        visited.add(url)
        print(f"{Colors.BLUE}[→] {url}{Colors.RESET}")
        emails, phones, soup, hidden, forms = scrape_page_ultimate(url, session)
        if emails:
            print(f"{Colors.GREEN}[+] Found {len(emails)} emails{Colors.RESET}")
        if hidden:
            print(f"{Colors.CYAN}[+] Found {len(hidden)} hidden URLs{Colors.RESET}")
        if forms:
            print(f"{Colors.MAGENTA}[+] Found {len(forms)} forms{Colors.RESET}")
        stats['sources'][url] = len(emails)
        return emails, phones, hidden, forms
    for level in range(depth):
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(scrape_url, url) for url in to_visit[:20]]
            for future in as_completed(futures):
                emails, phones, hidden, forms = future.result()
                all_emails.update(emails)
                all_phones.update(phones)
                all_hidden.update(hidden)
                all_forms.extend(forms)
        if level < depth - 1:
            to_visit = list(all_hidden - visited)[:30]
        time.sleep(1)
    return list(all_emails), list(all_phones), list(all_hidden), all_forms

def export_csv(emails, filename):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Email', 'Domain', 'Username'])
        for email in emails:
            parts = email.split('@')
            writer.writerow([email, parts[1] if len(parts) > 1 else '', parts[0] if len(parts) > 1 else ''])
    print(f"{Colors.GREEN}[✓] CSV saved: {filename}{Colors.RESET}")

def export_txt(emails, filename):
    with open(filename, 'w') as f:
        f.write('\n'.join(sorted(emails)))
    print(f"{Colors.GREEN}[✓] TXT saved: {filename}{Colors.RESET}")

def export_html(emails, phones, domain, hidden_urls, forms, filename):
    html = f"""<html><head><title>Makty Report - {domain}</title><style>body{{font-family:Arial;margin:20px;background:#f5f5f5}}h1{{color:#4CAF50}}table{{border-collapse:collapse;width:100%;background:white;margin:20px 0}}th,td{{border:1px solid #ddd;padding:12px;text-align:left}}th{{background:#4CAF50;color:white}}.stats{{background:white;padding:20px;margin:20px 0;border-radius:5px}}.stat-item{{display:inline-block;margin:10px 20px}}.stat-num{{font-size:24px;font-weight:bold;color:#4CAF50}}</style></head><body><h1>🔥 Makty ULTIMATE Report</h1><div class="stats"><div class="stat-item"><div class="stat-num">{len(emails)}</div><div>Total Emails</div></div><div class="stat-item"><div class="stat-num">{len(phones)}</div><div>Phone Numbers</div></div><div class="stat-item"><div class="stat-num">{len(hidden_urls)}</div><div>Hidden URLs</div></div><div class="stat-item"><div class="stat-num">{len(forms)}</div><div>Forms Found</div></div></div><p><b>Domain:</b> {domain}</p><p><b>Date:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p><h2>📧 Emails ({len(emails)})</h2><table><tr><th>#</th><th>Email</th><th>Domain</th></tr>"""
    for i, email in enumerate(sorted(emails), 1):
        domain_part = email.split('@')[1] if '@' in email else ''
        html += f"<tr><td>{i}</td><td>{email}</td><td>{domain_part}</td></tr>"
    html += "</table>"
    if phones:
        html += f"<h2>📱 Phone Numbers ({len(phones)})</h2><ul>"
        for phone in phones:
            html += f"<li>{phone}</li>"
        html += "</ul>"
    if hidden_urls:
        html += f"<h2>🔗 Hidden URLs ({len(hidden_urls[:50])})</h2><ul>"
        for url in list(hidden_urls)[:50]:
            html += f"<li><a href='{url}'>{url}</a></li>"
        html += "</ul>"
    if forms:
        html += f"<h2>📝 Forms Found ({len(forms)})</h2>"
        for i, form in enumerate(forms[:20], 1):
            html += f"<h3>Form {i}</h3><p><b>Action:</b> {form['action']}</p><p><b>Method:</b> {form['method']}</p><p><b>Inputs:</b> {len(form['inputs'])}</p>"
    html += f"<hr><p><i>Generated by Makty ULTIMATE v4.0</i></p></body></html>"
    with open(filename, 'w') as f:
        f.write(html)
    print(f"{Colors.GREEN}[✓] HTML report saved: {filename}{Colors.RESET}")

def export_json(data, filename):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"{Colors.GREEN}[✓] JSON saved: {filename}{Colors.RESET}")

def full_ultimate_scan(domain):
    print(f"{Colors.YELLOW}{Colors.BOLD}[*] ULTIMATE SCAN INITIATED{Colors.RESET}\n")
    all_emails, all_phones, all_hidden, all_forms = set(), set(), set(), []
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    scan_dir = os.path.join(report_dir, f"{domain.replace('.', '_')}_{timestamp}")
    os.makedirs(scan_dir, exist_ok=True)
    print(f"{Colors.CYAN}[*] Reports will be saved to: {scan_dir}{Colors.RESET}\n")
    print(f"{Colors.CYAN}[1/7] Multi-threaded Domain Crawler + Hidden URLs{Colors.RESET}")
    e1, p1, h1, f1 = domain_scraper_threaded(domain, 2)
    all_emails.update(e1)
    all_phones.update(p1)
    all_hidden.update(h1)
    all_forms.extend(f1)
    print(f"\n{Colors.CYAN}[2/7] Subdomain Enumeration & Scraping{Colors.RESET}")
    subs = subdomain_enum_fast(domain)
    for sub in subs[:10]:
        e, p, h, f = domain_scraper_threaded(sub, 1)
        all_emails.update(e)
        all_phones.update(p)
        all_hidden.update(h)
        all_forms.extend(f)
    print(f"\n{Colors.CYAN}[3/7] Wayback Machine{Colors.RESET}")
    all_emails.update(wayback_search(domain))
    print(f"\n{Colors.CYAN}[4/7] GitHub Code Search{Colors.RESET}")
    all_emails.update(github_search(domain))
    print(f"\n{Colors.CYAN}[5/7] Bing Search{Colors.RESET}")
    all_emails.update(bing_search(f"site:{domain} email"))
    print(f"\n{Colors.CYAN}[6/7] Email Validation{Colors.RESET}")
    validated = validate_emails(list(all_emails))
    print(f"\n{Colors.CYAN}[7/7] Exporting All Reports{Colors.RESET}")
    export_csv(validated['valid'], os.path.join(scan_dir, 'emails.csv'))
    export_txt(validated['valid'], os.path.join(scan_dir, 'emails.txt'))
    export_html(validated['valid'], list(all_phones), domain, list(all_hidden), all_forms, os.path.join(scan_dir, 'report.html'))
    export_json({'domain': domain, 'timestamp': timestamp, 'emails': validated, 'phones': list(all_phones), 'hidden_urls': list(all_hidden)[:100], 'forms': all_forms[:50], 'stats': stats}, os.path.join(scan_dir, 'full_data.json'))
    print(f"\n{Colors.GREEN}{Colors.BOLD}[✓] ALL REPORTS SAVED TO: {scan_dir}{Colors.RESET}")
    return validated['valid'], list(all_phones), scan_dir

def main_menu():
    banner()
    print(f"{Colors.WHITE}{Colors.BOLD}ULTIMATE MODULES:{Colors.RESET}\n")
    print(f"{Colors.CYAN}[1]{Colors.RESET} Domain Scraper (Multi-threaded + Hidden URLs)")
    print(f"{Colors.CYAN}[2]{Colors.RESET} Subdomain Finder (Fast)")
    print(f"{Colors.CYAN}[3]{Colors.RESET} Wayback Machine Search")
    print(f"{Colors.CYAN}[4]{Colors.RESET} GitHub Code Search")
    print(f"{Colors.CYAN}[5]{Colors.RESET} Email Validator")
    print(f"{Colors.CYAN}[6]{Colors.RESET} Email Pattern Generator")
    print(f"{Colors.CYAN}[7]{Colors.RESET} ULTIMATE SCAN (All + Auto-Save Reports)")
    print(f"{Colors.CYAN}[8]{Colors.RESET} Exit")
    return input(f"\n{Colors.MAGENTA}{Colors.BOLD}[>] Choice: {Colors.RESET}")

def main():
    print(f"{Colors.CYAN}[*] Reports directory: {report_dir}{Colors.RESET}\n")
    while True:
        choice = main_menu()
        if choice == '1':
            domain = input(f"\n{Colors.MAGENTA}[>] Domain: {Colors.RESET}")
            emails, phones, hidden, forms = domain_scraper_threaded(domain, 2)
            print(f"\n{Colors.GREEN}[+] Found {len(emails)} emails, {len(phones)} phones, {len(hidden)} hidden URLs, {len(forms)} forms{Colors.RESET}")
            for e in sorted(emails): print(f"{Colors.GREEN}  {e}{Colors.RESET}")
        elif choice == '2':
            domain = input(f"\n{Colors.MAGENTA}[>] Domain: {Colors.RESET}")
            subs = subdomain_enum_fast(domain)
            print(f"\n{Colors.GREEN}[+] Found {len(subs)} subdomains{Colors.RESET}")
        elif choice == '3':
            domain = input(f"\n{Colors.MAGENTA}[>] Domain: {Colors.RESET}")
            emails = wayback_search(domain)
            for e in emails: print(f"{Colors.GREEN}  {e}{Colors.RESET}")
        elif choice == '4':
            domain = input(f"\n{Colors.MAGENTA}[>] Domain: {Colors.RESET}")
            emails = github_search(domain)
            for e in emails: print(f"{Colors.GREEN}  {e}{Colors.RESET}")
        elif choice == '5':
            emails_input = input(f"\n{Colors.MAGENTA}[>] Enter emails (comma-separated): {Colors.RESET}")
            emails = [e.strip() for e in emails_input.split(',')]
            validated = validate_emails(emails)
            print(f"\n{Colors.GREEN}Valid:{Colors.RESET}")
            for e in validated['valid']: print(f"  {e}")
        elif choice == '6':
            domain = input(f"\n{Colors.MAGENTA}[>] Domain: {Colors.RESET}")
            names = input(f"{Colors.MAGENTA}[>] Names (comma-separated): {Colors.RESET}").split(',')
            patterns = generate_email_patterns(names, domain)
            print(f"\n{Colors.GREEN}[+] Generated {len(patterns)} patterns:{Colors.RESET}")
            for p in patterns: print(f"  {p}")
        elif choice == '7':
            domain = input(f"\n{Colors.MAGENTA}[>] Domain: {Colors.RESET}")
            emails, phones, scan_dir = full_ultimate_scan(domain)
            print(f"\n{Colors.GREEN}{Colors.BOLD}[✓] SCAN COMPLETE!{Colors.RESET}")
            print(f"{Colors.GREEN}Total Emails: {len(emails)}{Colors.RESET}")
            print(f"{Colors.GREEN}Total Phones: {len(phones)}{Colors.RESET}")
            print(f"{Colors.GREEN}Hidden URLs: {stats['hidden_urls']}{Colors.RESET}")
            print(f"{Colors.GREEN}Forms Found: {stats['forms']}{Colors.RESET}")
            print(f"{Colors.GREEN}Reports: {scan_dir}{Colors.RESET}")
            print(f"{Colors.CYAN}Files: emails.csv, emails.txt, report.html, full_data.json{Colors.RESET}")
        elif choice == '8':
            print(f"\n{Colors.YELLOW}[*] Exiting...{Colors.RESET}")
            sys.exit(0)
        input(f"\n{Colors.WHITE}Press Enter...{Colors.RESET}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}[*] Interrupted{Colors.RESET}")
