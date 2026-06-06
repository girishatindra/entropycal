import math


MIN_PASSWORD_LENGTH = 12
UPPERCASE_POOL = 26
LOWERCASE_POOL = 26
DIGIT_POOL = 10
SYMBOL_POOL = 33


# Identify charecter set

def identify(string):
    charset = {}
    for char in string:
        if char.isalpha():
            if char.isupper():
                charset['uppercase'] = UPPERCASE_POOL
            else:
                charset['lowercase'] = LOWERCASE_POOL
        elif char.isdigit():
            charset['digit'] = DIGIT_POOL
        else:
            charset['symbols'] = SYMBOL_POOL
    charset['length'] = len(string)
    return charset

def entropy(string):
    data = identify(string)
    pool_size = 0
    length = data['length']
    for key in data:
        if key == "length":
            continue
        pool_size += data[key]
    bits = round(math.log2(pool_size ** length))
    return {"data": data, "bit": bits}
    