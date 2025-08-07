import hashlib
import hmac


def encrypt(password):
    key = b'heil-PULAS@!'
    password = password.encode('utf-8')
    h = hmac.new(key, password, hashlib.sha256)
    hmac_result = h.hexdigest()
    return hmac_result


def verify(passw, password):
    encrypted_password = encrypt(passw)
    return hmac.compare_digest(password, encrypted_password)

