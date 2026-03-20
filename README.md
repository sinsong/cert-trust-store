# Certificate Trust Store
from community

## Terminology

- `pos` `+` | `neg` `-`
- cross ca: hidden ca don't inside root store and have cross sign by others

## Install (maybe)

Copy files into `/etc/ca-certificates/trust-source/blocklist`

## TODO:

- [ ] helper scripts
- [ ] `.p11-kit` generation
- [ ] how to add `reject` cert for OpenSSL?

# Usefull Links

- crt.sh Certificate Search https://crt.sh/
  - crt.sh Advanced... https://crt.sh/?a=1
  - crt.sh CA Issuers https://crt.sh/ca-issuers
- Common CA Database (CCADB) https://www.ccadb.org/
- Mozilla Wiki :: CA https://wiki.mozilla.org/CA

