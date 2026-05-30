from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Language codes
languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko"
}

# Translate Function
def translate_text():
    try:
        text = input_text.get("1.0", END).strip()

        if text == "":
            messagebox.showwarning("Warning", "Please enter text to translate!")
            return

        source = languages[source_lang.get()]
        target = languages[target_lang.get()]

        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", END)
        output_text.insert(END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# Copy Function
def copy_text():
    translated = output_text.get("1.0", END).strip()

    if translated:
        root.clipboard_clear()
        root.clipboard_append(translated)
        messagebox.showinfo("Success", "Translated text copied!")
    else:
        messagebox.showwarning("Warning", "Nothing to copy!")


# Clear Function
def clear_text():
    input_text.delete("1.0", END)
    output_text.delete("1.0", END)


# Main Window
root = Tk()
root.title("Language Translation Tool")
root.geometry("800x600")
root.configure(bg="#d9f3ff")

# Heading
title = Label(
    root,
    text="🌐 Language Translation Tool",
    font=("Arial", 20, "bold"),
    bg="#d9f3ff",
    fg="navy"
)
title.pack(pady=15)

# Input Label
Label(
    root,
    text="Enter Text",
    font=("Arial", 12, "bold"),
    bg="#d9f3ff"
).pack()

# Input Text Box
input_text = Text(
    root,
    height=7,
    width=80,
    font=("Arial", 11)
)
input_text.pack(pady=10)

# Language Selection Frame
lang_frame = Frame(root, bg="#d9f3ff")
lang_frame.pack(pady=10)

Label(
    lang_frame,
    text="Source Language",
    font=("Arial", 11, "bold"),
    bg="#d9f3ff"
).grid(row=0, column=0, padx=30)

Label(
    lang_frame,
    text="Target Language",
    font=("Arial", 11, "bold"),
    bg="#d9f3ff"
).grid(row=0, column=1, padx=30)

source_lang = StringVar()
target_lang = StringVar()

source_lang.set("English")
target_lang.set("Tamil")

source_menu = ttk.Combobox(
    lang_frame,
    textvariable=source_lang,
    values=list(languages.keys()),
    state="readonly",
    width=20
)
source_menu.grid(row=1, column=0, padx=30)

target_menu = ttk.Combobox(
    lang_frame,
    textvariable=target_lang,
    values=list(languages.keys()),
    state="readonly",
    width=20
)
target_menu.grid(row=1, column=1, padx=30)

# Buttons Frame
button_frame = Frame(root, bg="#d9f3ff")
button_frame.pack(pady=15)

Button(
    button_frame,
    text="Translate",
    font=("Arial", 11, "bold"),
    bg="green",
    fg="white",
    width=15,
    command=translate_text
).grid(row=0, column=0, padx=10)

Button(
    button_frame,
    text="Copy Translation",
    font=("Arial", 11, "bold"),
    bg="blue",
    fg="white",
    width=15,
    command=copy_text
).grid(row=0, column=1, padx=10)

Button(
    button_frame,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="red",
    fg="white",
    width=15,
    command=clear_text
).grid(row=0, column=2, padx=10)

# Output Label
Label(
    root,
    text="Translated Text",
    font=("Arial", 12, "bold"),
    bg="#d9f3ff"
).pack()

# Output Text Box
output_text = Text(
    root,
    height=7,
    width=80,
    font=("Arial", 11)
)
output_text.pack(pady=10)

# Footer
Label(
    root,
    text="Developed using Python, Tkinter & Deep Translator",
    font=("Arial", 10, "italic"),
    bg="#d9f3ff"
).pack(pady=10)

root.mainloop()