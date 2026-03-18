from pathlib import Path
from asn1crypto import pem, x509
import json
from pprint import pp

pkix_dir = Path('./pkix')
pem_files = list(pkix_dir.glob('neg-*/**/*.pem'))

# TODO: change to IndexBuilder
output = []

for pem_file in pem_files:
    with pem_file.open('rb') as f:
        type_name, headers, der_bytes = pem.unarmor(f.read())
        cert :x509.Certificate = x509.Certificate.load(der_bytes)
        output.append({
            "sha1": cert.sha1.hex(),
            "sha256": cert.sha256.hex(),
            "cn": cert.subject.native["common_name"],
        })

pp(output)
