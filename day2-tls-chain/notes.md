# Day 2: Inspecting Live TLS Certificate Chains
- `openssl s_client -servername <host> -connect <host>:443 -showcerts`: Pull full certificate chain (Root -> Intermediate -> Leaf).
- `Verify return code: 0 (ok)`: Confirms the chain is trusted and valid.
- `verify error:num=10:certificate has expired`: Confirms the server certificate passed its `notAfter` date.
