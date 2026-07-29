ch = input("Enter single character: ").strip()

if len(ch) != 1:
    print("Invalid Output")
else:
    result = None
    for c in ch:
        if c.isalpha():
            if c.lower() in "aeiou":
                result = "Vowel"
            else:
                result = "Consonant"
        else:
            result = "Invalid Output"
    print(result)