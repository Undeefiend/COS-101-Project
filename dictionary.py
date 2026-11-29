"""
nigerian_dictionary.py
A basic English Translation Dictionary for (5) Languages
Hausa, Yoruba, Igbo, Ibibio, and Tiv (20 words each).
"""

NIGERIAN_DICTIONARY = {
    "hausa": {
        "water": "ruwa",
        "food": "abinci",
        "house": "gida",
        "person": "mutum",
        "child": "yaro",
        "mother": "uwa",
        "father": "uba",
        "money": "kudi",
        "market": "kasuwa",
        "road": "hanya",
        "sun": "rana",
        "moon": "wata",
        "fire": "wuta",
        "book": "littafi",
        "friend": "aboki",
        "work": "aiki",
        "sleep": "barci",
        "love": "so",
        "peace": "zaman lafiya",
        "thank you": "na gode",
    },
    "yoruba": {
        "water": "omi",
        "food": "ounje",
        "house": "ile",
        "person": "eniyan",
        "child": "omo",
        "mother": "iya",
        "father": "baba",
        "money": "owo",
        "market": "oja",
        "road": "ona",
        "sun": "oorun",
        "moon": "osupa",
        "fire": "ina",
        "book": "iwe",
        "friend": "ore",
        "work": "ise",
        "sleep": "orun",
        "love": "ife",
        "peace": "alaafia",
        "thank you": "e se",
     },
    "igbo": {
        "water": "mmiri",
        "food": "nri",
        "house": "ulo",
        "person": "mmadu",
        "child": "nwa",
        "mother": "nne",
        "father": "nna",
        "money": "ego",
        "market": "ahia",
        "road": "uzo",
        "sun": "anyanwu",
        "moon": "onwa",
        "fire": "oku",
        "book": "akwukwo",
        "friend": "enyi",
        "work": "oru",
        "sleep": "ura",
        "love": "ihunanya",
        "peace": "udo",
        "thank you": "daalu",  
    },
    "tiv": {
        "water": "mnger",
        "food": "kwaghyan",
        "house": "ya",
        "person": "or",
        "child": "wan",
        "mother": "ngou",
        "father": "ter",
        "money": "inyaregh",
        "market": "kasua",
        "road": "gbenda",
        "sun": "iyange",
        "moon": "uwer",
        "fire": "usu",
        "book": "takerada",
        "friend": "hur-or",
        "work": "tom",
        "sleep": "mnyam",
        "love": "dooshima",
        "peace": "bem",
        "thank you": "m sugh u",
    },
        "ibie": {
        "water": "Amhe",
        "food": "Ami nale",
        "house": "Owa",
        "person": "Ogbo",
        "child": "Omo",
        "mother": "Eyoh",
        "father": "Eta",
        "money": "Ukpagho",
        "market": "Oki",
        "road": "Ode",
        "sun": "Ovho",
        "moon": "uki",
        "fire": "Ereh",
        "book": "Ebeh",
        "friend": "Ukpokia",
        "work": "Ukayia",
        "sleep": "Owese",
        "love": "ogweme",
        "peace": "ofome",
        "thank you": "Umakhale",
    },
}


def translate(word: str, language: str) -> str:
    """Translate an English word into the specified Nigerian language."""
    lang_key = language.strip().lower()
    word_key = word.strip().lower()

    if lang_key not in NIGERIAN_DICTIONARY:
        available = ", ".join(NIGERIAN_DICTIONARY.keys())
        return f"Language '{language}' not found. Available: {available}"

    translation = NIGERIAN_DICTIONARY[lang_key].get(word_key)
    if translation:
        return translation
    return f"'{word}' not found in the {language.capitalize()} dictionary."


if __name__ == "__main__":
    print("--- Nigerian Multi-Language Dictionary ---")
    sample_word = "water"
    for lang in NIGERIAN_DICTIONARY:
        print(f"{sample_word.capitalize()} in {lang.capitalize()}: {translate(sample_word, lang)}")

    print("\nInteractive Lookup (type 'exit' to quit):")
    while True:
        chosen_lang = input("\nEnter language (Hausa, Yoruba, Igbo, Ibibio, Tiv): ").strip()
        if chosen_lang.lower() == "exit":
            break
        chosen_word = input("Enter English word to translate: ").strip()
        if chosen_word.lower() == "exit":
            break
        print("Translation:", translate(chosen_word, chosen_lang))
