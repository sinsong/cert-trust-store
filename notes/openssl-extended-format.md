## format

```
-----BEGIN TRUSTED CERTIFICATE-----
Base64 encoded payload
-----END TRUSTED CERTIFICATE-----
```

inside the payload:
- first is X.509 certificate in DER encoding
- second is OpenSSL auxiliary information, includes:
  - trusted uses
  - rejected uses
  - alias

## notes

A blocked certificate will be rejected for all key usages (and purposes).

View auxiliary information using `-trustout` (`-text` is significant)

```bash
openssl x509 -in ${certificate} -text -trustout
```

check system trust store ( `-multi` for multiple certificates )

```bash
openssl x509 -multi -in /etc/ca-certificates/extracted/ca-bundle.trust.crt -text -trustout | less
```

## references

- search `X509_CERT_AUX` in OpenSSL codebase.
- openssl certaux ASN.1 definition in [GitHub: p11-glue/p11-kit](https://github.com/p11-glue/p11-kit/blob/511230aa9f11fca3e8186a24d93406151e21d415/common/openssl.asn#L10)

