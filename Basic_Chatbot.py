import tkinter as tk
from tkinter import scrolledtext

def chatbot_response(message):
    message = message.lower()

    if "hello" in message:
        return "Hi!"

    elif "how are you" in message:
        return "I'm fine, thanks!"

    elif "bye" in message:
        return "Goodbye!"

    else:
        return "Sorry, I don't understand. Try asking something else."

def send_message():
    message = entry.get().strip()

    if message == "":
        return

    chat_box.config(state="normal")
    chat_box.insert(tk.END, "You: " + message + "\n")
    chat_box.insert(tk.END, "Bot: " + chatbot_response(message) + "\n\n")
    chat_box.config(state="disabled")

    entry.delete(0, tk.END)
    chat_box.see(tk.END)

root = tk.Tk()
root.title("Simple Chatbot")
root.geometry("500x600")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Chatbot",
    font=("Arial", 22, "bold")
)
title.pack(pady=15)

chat_box = scrolledtext.ScrolledText(
    root,
    width=55,
    height=25,
    font=("Arial", 11),
    wrap=tk.WORD
)
chat_box.pack(padx=10, pady=10)
chat_box.config(state="disabled")

bottom_frame = tk.Frame(root)
bottom_frame.pack(pady=10)

entry = tk.Entry(
    bottom_frame,
    width=35,
    font=("Arial", 12)
)
entry.pack(side=tk.LEFT, padx=5)

send_button = tk.Button(
    bottom_frame,
    text="Send",
    font=("Arial", 11, "bold"),
    command=send_message
)
send_button.pack(side=tk.LEFT)

entry.bind("<Return>", lambda event: send_message())



entry.focus()

root.mainloop()