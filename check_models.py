import google.generativeai as genai

API_KEY = "AIzaSyBXJBL3RVhuOosOAq59Whk3lPLZi_k0pbA"

genai.configure(api_key=API_KEY)

print("Models that support generateContent:\n")
for m in genai.list_models():
    if "generateContent" in getattr(m, "supported_generation_methods", []):
        print(m.name)
