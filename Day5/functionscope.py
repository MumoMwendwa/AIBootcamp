# Example 1: Local Scope

def greet():
    # This variable only exists inside this function
    message = "Hello, Python learner!"
    print(message)  # Works fine here

greet()  # Calls the function
# print(message)  # ❌ This will cause an error if you uncomment it
# Because 'message' is local to the function greet()



# Example 2: Global Scope


name = "Alice"  # This is a global variable

def say_hello():
    print("Hello,", name)  # Can access global variable

say_hello()  # Output: Hello, Alice
print("Outside function:", name)  # Still accessible here
