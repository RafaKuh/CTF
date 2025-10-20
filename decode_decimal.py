s = """116 151 143 145 ..."""  # paste your string

try:
    # Try octal first
    print("Octal decode:", ''.join(chr(int(x,8)) for x in s.split()))
except:
    # Fallback to decimal
    print("Decimal decode:", ''.join(chr(int(x)) for x in s.split()))
