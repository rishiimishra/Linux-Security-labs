import sys, re
fname = sys.argv[1] if len(sys.argv) > 1 else "sample_auth.log"
counts = {}
for line in open(fname):
    if "Failed password" in line:
        m = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)
for ip, c in sorted(counts.items(), key=lambda x: -x[1]):
    status = "[ALERT: BRUTE FORCE]" if c >= 3 else "[WARN]"
    print(f"{status} IP: {ip} -> {c} failed attempts")
