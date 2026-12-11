with open('frontend/index.html', 'r', encoding='utf-8') as f:
    text = f.read()

print("Count of 'lang === en':", text.count("lang === 'en'"))
print("Count of 'lang === id':", text.count("lang === 'id'"))
print("Has Content Grid EN:", "Content Grid EN" in text)
print("Has Aturan EN Content:", "Aturan EN Content" in text)
print("Has Resistensi EN Content:", "Resistensi EN Content" in text)
print("Has Sediaan EN Content:", "Sediaan EN Content" in text)
