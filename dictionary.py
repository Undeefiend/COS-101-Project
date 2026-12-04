import tkinter as tk
from tkinter import ttk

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


def translate(word, language):

    lang_key = language.lower().strip()
    word_key = word.lower().strip()

    if lang_key not in NIGERIAN_DICTIONARY:
        return "Language not found."

    for english, native_word in NIGERIAN_DICTIONARY[lang_key].items():

        if native_word.lower() == word_key:
            return english

    return "Word not found."


root = tk.Tk()

root.icon = tk.PhotoImage(width=1, height=1)
root.iconphoto(True, root.icon)

root.title("NAIJA TRANSLATION")
root.geometry("450x400")
root.resizable(False, False)
root.configure(bg="white")
heading = tk.Label(
    root,
    text="NAIJA TRANSLATION",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="black"
)

heading.pack(pady=25)


language_var = tk.StringVar()

language_dropdown = ttk.Combobox(
    root,
    textvariable=language_var,
    values=list(NIGERIAN_DICTIONARY.keys()),
    state="readonly",
    font=("Arial", 12),
    width=25
)

language_dropdown.pack(pady=15)

language_dropdown.set("Select Language")


word_label = tk.Label(
    root,
    text="Enter Word",
    font=("Arial", 12),
    bg="white",
    fg="black"
)

word_label.pack(pady=10)

word_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=25,
    justify="center",
    bg="white",
    fg="black"
)

word_entry.pack(pady=5)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="white",
    fg="black",
    width=35,
    height=2,
    relief="flat",
    bd=0
)

result_label.pack(pady=20)


def translate_word():

    chosen_language = language_var.get()
    chosen_word = word_entry.get()

    if not chosen_language or chosen_language == "Select Language":
        result_label.config(text="Please select a language")
        return

    if not chosen_word.strip():
        result_label.config(text="Please enter a word")
        return

    result = translate(chosen_word, chosen_language)

    result_label.config(text=result)



translate_button = tk.Button(
    root,
    text="TRANSLATE",
    font=("Arial", 12, "bold"),
    command=translate_word,
    bg="white",
    fg="black",
    padx=25,
    pady=8
)

translate_button.pack(pady=5)

root.mainloop()


