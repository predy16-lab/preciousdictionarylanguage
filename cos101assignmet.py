# Literal syntax
Legbo_Dictionary= {
    "Come": "Fuu",
    "Go": "Se",
    "Come here": "Fu mani",
    "welcome": "Afor",
    "Good morning": "Ahaga",
    "Good night": "Agwolo",
    "Water": "Aci",
    "Mummy": "Ekka",
    "Daddy": "Ette",
    "God": "Eval",
    "Woman": "Gwano",
    "Drink": "Nngwa",
    "Rice": "Elesi",
    "Beans": "Agwa",
    "Person": "Enon",
    "Goat": "Ebbi",
    "Sibbling": "Wakka",
    "Child": "Wa-e",
    "Man": "Wadum",
    "Head": "Lettol"
}

while True:
    word = input("Enter an English word to translate to Legbo (or type 'exit' to quit): ").strip()

    if word == "":
        print("Please enter an English word to translate to Legbo.")
        continue

    if word.lower() == "exit":
        print("Goodbye!")
        break

    translation = Legbo_Dictionary.get(word.title())

    if translation:
        print(f"The Legbo translation of '{word}' is '{translation}'.")
    else:
        print("Word not found in the dictionary.")