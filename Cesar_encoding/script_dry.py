#script Vigenère Cipher Saladino Alessandro Giuseppe
class VigenereCipher:
    def __init__(self, key: str, alphabet: str = 'abcdefghijklmnopqrstuvwxyz'):
        self.key = key
        self.alphabet = alphabet
        self.n = len(alphabet) #we define the variable because is used more than once

    #we create a template method to avoid code duplication
    def _process_text(self, text: str, is_encoding: bool = True) -> str:
        result_text = []
        key_index = 0

        for character in text:
            if character in self.alphabet:
                char_pos = self.alphabet.index(character)
                key_char = self.key[key_index % len(self.key)]
                key_pos = self.alphabet.index(key_char)
                #if we are encoding we add the positions, if we are decoding we subtract them
                if is_encoding:
                    new_pos = (char_pos + key_pos) % self.n
                else:
                    new_pos = (char_pos - key_pos + self.n) % self.n

                result_text.append(self.alphabet[new_pos])
            else:
                result_text.append(character)

            key_index += 1
        return "".join(result_text)

    def encode(self, text: str) -> str:
        return self._process_text(text, is_encoding=True)

    def decode(self, text: str) -> str:
        return self._process_text(text, is_encoding=False)
