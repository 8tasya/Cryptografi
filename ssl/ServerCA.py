from cryptography import x509
from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from datetime import datetime, timedelta, UTC
import ipaddress

# ===============================
# 1. LOAD CA KEY & CA CERT
# ===============================
with open("ca.key", "rb") as f:
    ca_key = serialization.load_pem_private_key(
        f.read(),
        password=None
    )

with open("ca.crt", "rb") as f:
    ca_cert = x509.load_pem_x509_certificate(f.read())

# ===============================
# 2. GENERATE SERVER PRIVATE KEY
# ===============================
server_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=4096
)

# ===============================
# 3. SERVER SUBJECT
# ===============================
server_subject = x509.Name([
    x509.NameAttribute(NameOID.COUNTRY_NAME, "ID"),
    x509.NameAttribute(NameOID.ORGANIZATION_NAME, "windi tasya"),
    x509.NameAttribute(NameOID.COMMON_NAME, "localhost"),
])

# ===============================
# 4. BUILD SERVER CERT (SIGNED BY CA)
# ===============================
server_cert = (
    x509.CertificateBuilder()
    .subject_name(server_subject)
    .issuer_name(ca_cert.subject)
    .public_key(server_key.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(datetime.now(UTC))
    .not_valid_after(datetime.now(UTC) + timedelta(days=365))
    .add_extension(
        x509.SubjectAlternativeName([
            x509.DNSName("localhost"),
            x509.IPAddress(ipaddress.IPv4Address("127.0.0.1"))
        ]),
        critical=False
    )
    .add_extension(
        x509.BasicConstraints(ca=False, path_length=None),
        critical=True
    )
    .add_extension(
        x509.KeyUsage(
            digital_signature=True,
            key_encipherment=True,
            content_commitment=False,
            data_encipherment=False,
            key_agreement=False,
            key_cert_sign=False,
            crl_sign=False,
            encipher_only=False,
            decipher_only=False,
        ),
        critical=True
    )
    .add_extension(
        x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]),
        critical=False
    )
    .sign(ca_key, hashes.SHA256())
)

# ===============================
# 5. SAVE SERVER FILES
# ===============================
with open("server.key", "wb") as f:
    f.write(
        server_key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.TraditionalOpenSSL,
            serialization.NoEncryption()
        )
    )

with open("server.crt", "wb") as f:
    f.write(server_cert.public_bytes(serialization.Encoding.PEM))

print("✅ Server certificate berhasil ditandatangani oleh CA")