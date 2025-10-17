import google.generativeai as genai

# Set your API key
genai.configure(api_key="AIzaSyCeC03aGPVj5cQ1EfURE7RUDFjJ-whXoIs")

for m in genai.list_models():
    print(m.name)

# create a model instance
model = genai.GenerativeModel("gemini-2.0-flash")

# Generate a response
response = model.generate_content("Write a short story about a lazy dog who learns to code.")
print(response.text)

# filepath: c:\Users\mwend\OneDrive\Desktop\AIBootcamp\Day7\main.py

