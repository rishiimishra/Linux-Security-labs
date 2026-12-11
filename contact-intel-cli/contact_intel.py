import sys, re, urllib.request, json
target = sys.argv[1].strip() if len(sys.argv) > 1 else input("Enter email or +phone: ").strip()
if "@" in target:
    user, domain = target.split("@", 1)
    print(f"[+] Type: Email Address\n[+] User: {user}\n[+] Domain: {domain}")
    url = f"https://dns.google/resolve?name={domain}&type=MX"
    res = json.loads(urllib.request.urlopen(url).read().decode())
    mx = [a["data"] for a in res.get("Answer", [])]
    print(f"[+] Mail Servers (MX): {mx if mx else "None found (Invalid/Inactive domain)"}")
elif target.startswith("+"):
    digits = re.sub(r"\D", "", target)
    codes = {"91": "India (+91)", "1": "USA/Canada (+1)", "44": "UK (+44)", "971": "UAE (+971)"}
    region = next((v for k, v in codes.items() if digits.startswith(k)), "International / Other")
    valid = 10 <= len(digits) <= 15
    print(f"[+] Type: Phone Number\n[+] E.164 Format: +{digits}\n[+] Region: {region}\n[+] Length Valid: {valid} ({len(digits)} digits)")
else:
    print("[-] Enter a valid email (user@domain.com) or phone with country code (+91...)")
