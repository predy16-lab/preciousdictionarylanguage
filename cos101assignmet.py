# Literal syntax
Nigerian_languages = {
        "Legbo(Cross River)": {
            "Fuu": "Come",
            "se": "Go",
            "Fu mani": "Come here",
            "Afor": "Welcome",
            "Ahaga": "Good morning",
            "Agwolo": "Good night",
            "Aci": "Water",
            "Ekka": "Mummy",
            "Ette": "Daddy",
            "Eval": "God",
            "Gwano": "Woman",
            "Nngwa": "Drink",
            "Elesi": "Rice",
            "Agwa": "Beans",
            "Enon": "Person",
            "Ebbi": "Goat",
            "Wakka": "Sibling",
            "Wa-e": "Child",
            "Wadum": "Man",
            "Lettol": "Head"
        },


}


#print code
print("===== ENGLISH TO LEGBO DICTIONARY =====")
print("Available language: Legbo")

choice = input("Select a language to translate to: ")
choice = choice.lower().strip()

if choice == "legbo":
    selected_dictionary = Nigerian_languages["Legbo(Cross River)"]
    language = "Legbo"
else:
    print("Invalid choice. Please type Legbo.")
    selected_dictionary = None

if selected_dictionary is not None:
    print("\nYou selected", language)
    print("Available words are:")
    for word in selected_dictionary:
        print(word)

    word = input("\nEnter English word to translate: ")
    word = word.lower().strip()

    if word in selected_dictionary:
        print("Translation in", language, "is:", selected_dictionary[word])
    else:
        print("Word not found in dictionary")

    print("Thank you for using the dictionary.")