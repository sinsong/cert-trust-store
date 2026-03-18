## crtsh

download from crtsh

```bash
curl 'url' | openssl x509 -in /dev/stdin -text -out Name.pem
```

## OpenSSL

查看证书

```bash
openssl x509 -in $input -text
```

转换 pem 并加上注释

```bash
openssl x509 -in $input -text -out $output
```
