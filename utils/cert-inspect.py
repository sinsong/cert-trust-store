import sys
from asn1crypto import pem, x509
from pprint import pp

with open( sys.argv[1], 'rb' ) as f:
    der_bytes = f.read()
    # 如果是 pem 转换为 der
    if pem.detect(der_bytes):
        type_name, header, der_bytes = pem.unarmor(der_bytes)
    # 这里假设不是 pem 就是 der
    cert :x509.Certificate = x509.Certificate.load(der_bytes)

    pp(cert.native)
