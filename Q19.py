def is_palindrome(s):
    return s == s[::-1]

print("Is 'level' palindrome?:", is_palindrome("level"))