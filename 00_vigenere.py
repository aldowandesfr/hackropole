import json

ALPHABET = [
    'A',
    'B',
    'C',
    'D',
    'E',
    'F',
    'G',
    'H',
    'I',
    'J',
    'K',
    'L',
    'M',
    'N',
    'O',
    'P',
    'Q',
    'R',
    'S',
    'T',
    'U',
    'V',
    'W',
    'X',
    'Y',
    'Z',
]
assert len(ALPHABET) == 26

VIGENERE_KEY_MAP = dict()
for i, letter in enumerate(ALPHABET):
    start = ALPHABET[i:]
    remain_number = 26 - len(start)
    remain = ALPHABET[0:remain_number] 
    VIGENERE_KEY_MAP[letter] = start + remain

# print(json.dumps(VIGENERE_MAP, indent=4))


str = """
Gqfltwj emgj clgfv ! Aqltj rjqhjsksg ekxuaqs, ua xtwk
n'feuguvwb gkwp xwj, ujts f'npxkqvjgw nw tjuwcz
ugwygjtfkf qz uw efezg sqk gspwonu. Jgsfwb-aqmu f
Pspygk nj 29 cntnn hqzt dg igtwy fw xtvjg rkkunqf.
"""

code = 'FCSC'

code_repeated = ''
decoded = ''

index_code_letter = 0
for letter in str:
    if letter.isalpha():
        code_letter = code[index_code_letter]
        code_repeated += code_letter
        possible = VIGENERE_KEY_MAP[code_letter.upper()]
        for j, _letter in enumerate(possible):
            if _letter.lower() == letter.lower():
                decoded += ALPHABET[j]
                break
        else:
            assert False
        index_code_letter = (1 + index_code_letter) % len(code)
    else:
        code_repeated += letter
        decoded += letter


print(decoded)
