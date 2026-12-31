#!/bin/sh
# Runs inside the proxy. To read which site a request is for, Squid has to answer in place of
# that site, with a certificate that the sandbox trusts. The key for those is made here at each
# start and stays in memory. Only the certificate goes to the sandbox, through /ca.
set -eu
umask 077
openssl req -x509 -newkey rsa:2048 -nodes -days 30 -subj "/CN=shallnotparse sandbox" \
    -addext "basicConstraints=critical,CA:TRUE,pathlen:0" -addext "keyUsage=critical,keyCertSign,cRLSign" \
    -keyout /tmp/key.pem -out /tmp/cert.pem 2>/dev/null
cat /tmp/cert.pem /tmp/key.pem >/tmp/ca.pem
rm /tmp/key.pem
/usr/lib/squid/security_file_certgen -c -s /tmp/certificates -M 4MB >/dev/null
umask 022
cat /tmp/cert.pem >/ca/new.pem
mv /ca/new.pem /ca/ca.pem
exec squid -N -f /etc/squid/squid.conf
