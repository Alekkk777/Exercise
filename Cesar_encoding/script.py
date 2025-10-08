#define a class with methods for encoding and decoding text
class VigenèreCipher:
    def __init__(self,text,key): #init method for define variables
        self.text = text.lower()
        self.key = key.lower()
        self.alphabet = 'abcdefghijklmnopqrstuvwxyz'

    def verify_key(self):
        if not self.key:
            print("Chiave vuota")
            return False
        for character in self.key:
            if character not in self.alphabet:
                print(f"La chiave '{self.key}' non è valida, contiene caratteri non dell'alfabeto")
                return False
        return True

    
    def encode(self):
        if not self.verify_key():
            return "Errore: chiave non valida"
        #creiamo una variabile per il testo codificato
        encoded_text = ''
        #verifichiamo che la chiave sia valida
        self.verify_key()
        key_index = 0
        #creiamo un ciclo per ogni lettera del testo
        for character in self.text:
            if character in self.alphabet:
                char_pos = self.alphabet.index(character)
                key_char = self.key[key_index % len(self.key)]
                key_pos = self.alphabet.index(key_char)
                new_pos = (char_pos + key_pos) % len(self.alphabet)
                encoded_text += self.alphabet[new_pos]
            else:
                encoded_text += character
            
            key_index += 1 
        return encoded_text
    
    def decode(self):
        if not self.verify_key():
            return "Errore: chiave non valida"
        decoded_text = ''
        self.verify_key()
        key_index = 0
        for character in self.text:
            if character in self.alphabet:
                char_pos = self.alphabet.index(character)
                key_char = self.key[key_index % len(self.key)]
                key_pos = self.alphabet.index(key_char)
                new_pos = (char_pos - key_pos + len(self.alphabet)) % len(self.alphabet)
                decoded_text += self.alphabet[new_pos]
            else:
                decoded_text += character
            
            key_index += 1 
        return decoded_text
