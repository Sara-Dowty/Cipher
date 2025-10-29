class Cipher:
    def encrypt (self, stringToEncrypt, key):
        
        if stringToEncrypt == "":
            raise ValueError
        if not key or not isinstance(key, str) or not key.isalpha():
            raise ValueError

        cipher = ""
        i = 0
        key = key.lower()
        #loop through string to encrypt, keep caps, and ignore numbers
        for char in stringToEncrypt:
            if char.isalpha():
                shift = ord(key[i%len(key)]) - ord('a')
                if char.isupper():
                    encryptedchar = chr((ord(char) - ord("A") + shift) % 26 + ord("A"))
                elif char.islower():
                    encryptedchar = chr((ord(char) - ord("a") + shift) % 26 + ord("a"))
                cipher += encryptedchar 
                i += 1
            else:
                cipher += char
        return cipher

    def decrypt (self, stringToDecrypt, key):
        if stringToDecrypt == "":
            raise ValueError
        if not key or not isinstance(key, str) or not key.isalpha():
            raise ValueError
        phrase = ""
        i = 0  
        key = key.lower()

        #loop through string to decrypt, keep caps, and ignore numbers
        for char in stringToDecrypt:
            if char.isalpha():
                shift = ord(key[i%len(key)]) - ord('a')
                if char.isupper():
                    decryptedchar =  chr((ord(char) - ord("A") - shift) % 26 + ord("A"))
                elif char.islower():
                    decryptedchar = chr((ord(char) - ord("a") - shift) % 26 + ord("a"))
                phrase += decryptedchar 
                i += 1
            else:
                phrase += char
        return phrase