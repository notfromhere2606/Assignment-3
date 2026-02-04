def get_acronym(s):
    return "".join(w[0].upper() for w in s.split())

print(get_acronym("unidentified foreign object"))