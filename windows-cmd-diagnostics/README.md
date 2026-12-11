# Windows CMD L2 Diagnostics (`l2_diag.bat`)

Zero-dependency Windows Batch utility built for restricted enterprise environments where third-party software installation is disabled.

## Capabilities
- **DNS Triage (`nslookup`):** Verifies domain-to-IP resolution.
- **HTTP Header Inspection (`curl -I`):** Checks live server response codes (`200 OK`, redirects, or blocks).
- **Cryptographic Integrity (`certutil`):** Computes SHA-256 file checksums without external tools.

## Usage
Run `l2_diag.bat` inside Windows Command Prompt (`cmd.exe`) and enter any target domain when prompted.
