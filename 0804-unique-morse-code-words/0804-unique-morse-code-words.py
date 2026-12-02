class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:


        morse = {
            'a': '.-', 'b': '-...', 'c': '-.-.',
            'd': '-..', 'e': '.', 'f': '..-.',
            'g': '--.', 'h': '....', 'i': '..',
            'j': '.---', 'k': '-.-', 'l': '.-..',
            'm': '--', 'n': '-.', 'o': '---',
            'p': '.--.', 'q': '--.-', 'r': '.-.',
            's': '...', 't': '-', 'u': '..-',
            'v': '...-', 'w': '.--', 'x': '-..-',
            'y': '-.--', 'z': '--..'
        }

        unique = set()

        for name in words:
            ans = ''

            for x in name:
                ans += morse[x]

            unique.add(ans)

        return len(unique)
        