def case_counts(text):
    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    return upper, lower

u, l = case_counts("HeLLo WoRLd")
print("Uppercase:", u, "Lowercase:", l)