# Create two strings
str1 = "listen"
str2 = "silent"

# Check if they have same letters
if set(str1) == set(str2):
    print("The strings are anagrams (using sets)")
else:
    print("The strings are not anagrams")
