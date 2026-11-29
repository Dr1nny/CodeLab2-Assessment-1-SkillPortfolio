# Exercise 2 Codelab 2
from tkinter import *
import random
import os
from tkinter import messagebox

JOKE_FILE = "randomJokes.txt"# name of the text file with jokes

#Function Keys Section
def loadJokes():#Loads the joke from "randomJokes.txt"
    # Build the full path to the file that sits next to this .py file
    joke_folder = os.path.dirname(os.path.abspath(__file__))a
    path = os.path.join(joke_folder, JOKE_FILE)

    jokes = []# will hold (setup, punchline) pairs
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()# remove newline/spaces
            if "?" in line:# only lines with a ? are valid jokes
                setup, punchline = line.split("?", 1)# split at the FIRST ?
                jokes.append((setup.strip() + "?", punchline.strip()))
    return jokes


def destroy():#Closes The App
    answer = messagebox.askyesno("Exit", "Would you like to close the app?")
    if answer:
        root.destroy()

def jokeScreen():# Builds the joke page directly on the root window
    jokes = loadJokes()# read the file fresh each time
    state = {"joke": None}# small dict so nested funcs can share state

    # Title
    Label(root, text="Alexa Joke Assistant", font=("Tahoma", 24, "bold"), bg="#22628e", fg="white").pack(pady=15)

    # White card that holds the setup + punchline
    card = Frame(root, bg="white", relief=RIDGE, bd=2)
    card.pack(padx=80, pady=10)

    setup_label = Label(card, text="Click 'Alexa tell me a Joke' to start!",font=("Tahoma", 16), bg="white", fg="#34495e",wraplength=700)
    setup_label.pack(pady=(30, 10))

    punchline_label = Label(card, text="",font=("Tahoma", 15, "italic"), bg="white",fg="#e74c3c", wraplength=700)
    punchline_label.pack(pady=(0, 30))

    # Button frame below the card
    button_frame = Frame(root, bg="#22628e")
    button_frame.pack(pady=15)

    def tellJoke():# Pick a random joke and show its setup
        if not jokes:
            messagebox.showwarning("No Jokes", "No jokes could be loaded.")
            return
        state["joke"] = random.choice(jokes)
        setup_label.config(text=state["joke"][0])
        punchline_label.config(text="")
        punchline_btn.config(state=NORMAL)# can now reveal
        # Reset the Alexa button text back to the original
        alexa_btn.config(text="Alexa tell me a Joke")

    def showPunchline():# Reveal the punchline of the current joke
        punchline_label.config(text="Punchline: " + state["joke"][1])
        punchline_btn.config(state=DISABLED) #Disables the button so the puncline wont be repeated
        # After revealing, offer "another joke"
        alexa_btn.config(text="Alexa tell me another joke")

    # Alexa tell me a Joke button
    alexa_btn = Button(button_frame, text="Alexa tell me a Joke",font=("Tahoma", 14, "bold"),fg="black",width=28, height=2, command=tellJoke)
    alexa_btn.grid(row=0, column=0, padx=5, pady=5)

    # Show Punchline button
    punchline_btn = Button(button_frame, text="Show Punchline", font=("Tahoma", 14, "bold"), fg="gold", width=28, height=2, state=DISABLED, command=showPunchline)
    punchline_btn.grid(row=1, column=0, padx=5, pady=5)

    # Next Joke button
    Button(button_frame, text="Next Joke", font=("Tahoma", 14, "bold"), fg="black", width=28, height=2, command=tellJoke).grid(row=2, column=0, padx=5, pady=5)

    # Quit button
    Button(button_frame, text="Quit", font=("Tahoma", 14, "bold"), fg="red", width=28, height=2, command=destroy).grid(row=3, column=0, padx=5, pady=5)

#Set output window
root = Tk()
root.title("Alexa The Joker")
root.geometry("800x550")
root.config(bg="#22628e")

jokeScreen()# Call the function right away to start the application

root.mainloop()
