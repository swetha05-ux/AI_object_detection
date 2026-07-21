import ollama
import tkinter as tk
from tkinter import scrolledtext

def edu():
    user = entry.get()
    if not user:
        return

    chat_area.insert(tk.END,f"You:{user}\n","user")
    chat_area.see(tk.END)
    entry.delete(0,tk.END)
    try:
        response = ollama.chat(
            model = "phi3:mini",
            messages = [
                {
                    "role":"user",
                    "content":f"Act as a Education Assistant {user}"
                }
            ]
        )

        ans = response["message"]["content"]

        chat_area.insert(tk.END,f"Bot:{ans}\n","bot")
        chat_area.see(tk.END)
    except Exception as e:
        chat_area.insert(tk.END, f"ErrorL{e}\n\n","error")
        chat_area.see(tk.END)


root = tk.Tk()
root.title("Education Assistant")
root.geometry("700x500")


chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial",11)
)
chat_area.pack(padx=10,pady=10,fill=tk.BOTH,expand=True)
chat_area.tag_config("user", foreground="purple", font=("Arial", 11, "bold"))
chat_area.tag_config("bot", foreground="black")    
chat_area.tag_config("error", foreground="red")

entry = tk.Entry(
    root, font= ("Arial",12), fg="purple"
)
entry.pack(padx=10,pady=5,fill=tk.X)

btn = tk.Button(
    root, text="Send",command = edu,font=("Arial",11,"bold")
)
btn.pack(pady=5)

entry.bind("<Return>",lambda event:edu())
root.mainloop()