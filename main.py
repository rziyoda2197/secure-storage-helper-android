import android
from android import Android, SharedPreferences

class SecureStorage:
    def __init__(self, context):
        self.context = context
        self.shared_preferences = SharedPreferences(context, "secure_storage")

    def set_secure_value(self, key, value):
        encrypted_value = self.encrypt(value)
        self.shared_preferences.edit().putString(key, encrypted_value).apply()

    def get_secure_value(self, key):
        encrypted_value = self.shared_preferences.getString(key, "")
        return self.decrypt(encrypted_value)

    def encrypt(self, value):
        # Android 10 dan oldin ishlatiladi
        if android.sdk_version < 29:
            from cryptography.fernet import Fernet
            key = Fernet.generate_key()
            cipher_suite = Fernet(key)
            encrypted_value = cipher_suite.encrypt(value.encode())
            return encrypted_value.decode()
        # Android 10 dan keyin ishlatiladi
        else:
            from javax.crypto import Cipher
            from javax.crypto.spec import IvParameterSpec, SecretKeySpec
            from java.security import KeyFactory
            from java.security.spec import PKCS8EncodedKeySpec
            from java.util import Base64
            from android.security import KeyStore
            key = KeyStore.getInstance().get("android.security.keystore").get("my_key")
            cipher_suite = Cipher.getInstance("AES/CBC/PKCS7Padding")
            cipher_suite.init(Cipher.ENCRYPT_MODE, SecretKeySpec(key.getEncoded(), "AES"), IvParameterSpec(Base64.decode(key.get("IV").getBytes(), Base64.NO_WRAP)))
            encrypted_value = cipher_suite.doFinal(value.encode())
            return Base64.encodeBytes(encrypted_value)

    def decrypt(self, encrypted_value):
        # Android 10 dan oldin ishlatiladi
        if android.sdk_version < 29:
            from cryptography.fernet import Fernet
            key = Fernet.generate_key()
            cipher_suite = Fernet(key)
            decrypted_value = cipher_suite.decrypt(encrypted_value.encode())
            return decrypted_value.decode()
        # Android 10 dan keyin ishlatiladi
        else:
            from javax.crypto import Cipher
            from javax.crypto.spec import IvParameterSpec, SecretKeySpec
            from java.security import KeyFactory
            from java.security.spec import PKCS8EncodedKeySpec
            from java.util import Base64
            from android.security import KeyStore
            key = KeyStore.getInstance().get("android.security.keystore").get("my_key")
            cipher_suite = Cipher.getInstance("AES/CBC/PKCS7Padding")
            cipher_suite.init(Cipher.DECRYPT_MODE, SecretKeySpec(key.getEncoded(), "AES"), IvParameterSpec(Base64.decode(key.get("IV").getBytes(), Base64.NO_WRAP)))
            decrypted_value = cipher_suite.doFinal(Base64.decode(encrypted_value, Base64.NO_WRAP))
            return decrypted_value.decode()
```

Kodni ishlatish uchun quyidagilarini amalga oshiring:

1. Android SDK 29 dan oldin ishlatilayotganligini tekshiring. Agar SDK 29 dan oldin ishlatilayotgan bo'lsa, `android.sdk_version < 29` qismidan foydalaning.
2. `SecureStorage` klassini yaratib, `context` ni berib, shu klassga `set_secure_value` va `get_secure_value` metodlarini chaqiring.
3. `set_secure_value` metodidan foydalanib, ma'lumotni yozib qo'yib, `get_secure_value` metodidan foydalanib, ma'lumotni o'qib olib, uni ishlatib ko'ring.
