import hashlib

class RSASignature:
    def __init__(self):
        # =================================
        # PARAMETER RSA (SESUAI SLIDE)
        # =================================
        self.n = 223427
        self.priv_key = 171635
        self.pub_key = 731

    def calculate_hash(self, message):
        """Calculates MD5 hash of the message."""
        hash_hex = hashlib.md5(message.encode()).hexdigest().upper()
        hash_dec = int(hash_hex, 16)
        return hash_hex, hash_dec

    def sign_message(self, hash_dec):
        """Signs the message hash using private key."""
        # Signature = (hash_dec ^ priv_key) % n
        signature = pow(hash_dec, self.priv_key, self.n)
        return signature

    def verify_signature(self, signature):
        """Decrypts the signature to get the hash digest using public key."""
        # h' = (signature ^ pub_key) % n
        h_prime = pow(signature, self.pub_key, self.n)
        return h_prime

    def verify_check(self, h_mod, h_prime):
        """Checks if calculated hash matches decrypted hash."""
        return h_mod == h_prime