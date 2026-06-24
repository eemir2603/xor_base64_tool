import base64

def xor_cipher(text, key):
    """Her karakteri anahtarın ilgili karakteri ile XOR'lar."""
    ciphered = []
    for i in range(len(text)):
        # Karakterlerin ASCII değerlerini (ord) alıp XOR'luyoruz
        # Anahtar metinden kısaysa döngüsel olarak (modulo) anahtarı tekrar et
        char_xor = ord(text[i]) ^ ord(key[i % len(key)])
        ciphered.append(chr(char_xor))
    return "".join(ciphered)

def encrypt_data(plain_text, key):
    """Veriyi XOR'lar ve ardından Base64 ile kodlar."""
    # 1. Adım: XOR Şifrelemesi
    xor_result = xor_cipher(plain_text, key)
    
    # 2. Adım: Base64 Kodlaması (Metni byte'a çevirip kodluyoruz)
    raw_bytes = xor_result.encode('utf-8')
    base64_bytes = base64.b64encode(raw_bytes)
    return base64_bytes.decode('utf-8')

def decrypt_data(cipher_text, key):
    """Base64 kodunu çözer ve ardından XOR ile orijinal veriyi getirir."""
    # 1. Adım: Base64 Çözme
    raw_bytes = base64.b64decode(cipher_text.encode('utf-8'))
    xor_string = raw_bytes.decode('utf-8')
    
    # 2. Adım: XOR ile Orijinal Metne Dönme
    return xor_cipher(xor_string, key)

# --- Test Alanı ---
secret_key = "Agartha99"
my_message = "William and Sally are safe."

print("--- KRİPTOGRAFİ LABORATUVARI ---")
print(f"Orijinal Metin: {my_message}")

# Şifreleme
encrypted = encrypt_data(my_message, secret_key)
print(f"Şifrelenmiş (XOR + Base64): {encrypted}")

# Çözme
decrypted = decrypt_data(encrypted, secret_key)
print(f"Çözülmüş Orijinal Metin: {decrypted}")