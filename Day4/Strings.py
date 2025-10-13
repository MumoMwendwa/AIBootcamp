# string.py
# -------------------------------
# Basic string examples for quick learning & revision
# Covers: creation, concatenation, string methods, length, and formatting

# 1️⃣ Creating Strings
name = "Alice"
language = 'Python'
greeting = "Hello"

print(name)
print(language)
print(greeting)

# 2️⃣ String Concatenation (joining strings)
message = greeting + " " + name + "! Welcome to " + language + "."
print(message)  # Output: Hello Alice! Welcome to Python.

# 5️⃣ Useful String Methods
text = "  python is fun and powerful  "
print(text.upper())       # Convert to UPPERCASE
print(text.lower())       # Convert to lowercase
print(text.title())       # Capitalize each word
print(text.strip())       # Remove spaces at the start and end
print(text.replace("fun", "awesome"))  # Replace a word
print(text.split())       # Split into a list of words (by spaces)

# 6️⃣ String Length
length = len(text)
print("Length of text:", length)

# 7️⃣ String Formatting

age = 23

# a) Using f-strings (modern and easiest)
print(f"My name is {name}, I am {age}, and I love {language}!")

# b) Using .format()
print("My name is {}, I am {}, and I love {}!".format(name, age, language))

# c) Using % formatting (older style)
print("My name is %s, I am %d, and I love %s!" % (name, age, language))

# -------------------------------
# End of string.py
