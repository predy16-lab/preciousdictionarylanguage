urhobo_dictionary = {
    'hello': 'Migwo',
    'good morning': 'Ekaro',
    'good afternoon': 'Ekuo',
    'good evening': 'Ehi',
    'thank you': 'Ese',
    'please': 'Jo',
    'water': 'Ame',
    'food': 'Emu',
    'house': 'Uwe',
    'mother': 'Oni',
    'father': 'Osomo',
    'child': 'Omo',
    'king': 'Ovie',
    'man': 'Oshare',
    'woman': 'Aye',
    'friend': 'Oghwru',
    'love': 'Ufuoma',
    'god': 'Oghene',
    'money': 'Igho',
    'market': 'Eki'
}

print("===== ENGLISH TO URHOBO DICTIONARY =====")
print("Available language: Urhobo")

choice = input("Select a language to translate to: ")
choice = choice.lower().strip()

if choice == "urhobo":
    selected_dictionary = urhobo_dictionary
    language = "Urhobo"
else:
    print("Invalid choice. Please type Urhobo.")
    selected_dictionary = None

if selected_dictionary != None:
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