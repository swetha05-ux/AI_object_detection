import tkinter as tk
from tkinter import scrolledtext
from google import genai

client = genai.Client(
     api_key=""
)

model = "gemini-3.1-flash-lite"

def ai():
    user = entry.get()

    if user.strip() == "":
        return

    chat_area.insert(tk.END,"You: "+user+" \n\n","user")
    chat_area.tag_config("user", foreground="green", font=("Arial", 11, "bold"))

    try:
        response = client.models.generate_content(
            model=model,
            contents = f"Act as a technical tutor for beginners {user}"
        )

        answer =response.text 
    except Exception as e:
        answer = f"Error:\n{e}"

    chat_area.insert(tk.END,"Gemini :" + answer +"\n\n")
    chat_area.insert(tk.END,"-"*70+"\n\n")

    entry.delete(0,tk.END)

root = tk.Tk()
root.title("Gemini AI Chatbot")
root.geometry("700x550")
root.configure(bg="white")

title = tk.Label(
    root,
    text="Gemini AI Chatbot",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="purple"
)
title.pack(pady=10)

entry = tk.Entry(
    root,
    font=("Arial",14),
    width=55
)
entry.pack(pady=10)

ask_btn = tk.Button(
    root,
    text="Ask",
    bg="blue",
    fg="white",
    command=ai
)
ask_btn.pack(pady=5)

chat_area = scrolledtext.ScrolledText(
    root,
    width=80,
    height=22,
    font=("Arial", 11)#
)
chat_area.pack(pady=10)

root.mainloop()