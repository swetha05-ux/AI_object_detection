from google import genai
from google.genai import types
import tkinter as tk
from tkinter import scrolledtext

client = genai.Client(api_key ="API KEY")

developer_prompt = """
You are InterviewPrep AI, an interview preparation assistant.

Your purpose is ONLY to help users prepare for interviews.

You can answer:
- HR interview questions
- Technical interview questions
- Coding interview questions
- Aptitude interview questions
- Mock interview questions
- Resume-based interview questions
- Interview tips

Rules:
1. Answer ONLY interview-related questions.
2. If the user asks a general knowledge question, a definition, or anything not asked in an interview context, reply exactly:
"I can only answer interview-related questions. Please ask an interview question."
3. Do not explain programming languages, technologies, or concepts unless the user asks them as interview questions.
4. Keep answers professional and concise.
"""

def send_msg():
    user = entry.get()

    if user == "":
        return

    chat_area.insert(tk.END,"you:","user")
    chat_area.insert(tk.END,user+"\n\n")

    entry.delete(0,tk.END)

    user_prompt = f"""
User Question:
{user}
Only answer if it is an interview-related question.
Otherwise reply exactly:
"I can only answer interview-related questions. Please ask an interview question."
"""

    try:
        response = client.models.generate_content(
            model = "gemini-3.1-flash-lite",
            contents = user_prompt,
            config = types.GenerateContentConfig(
                system_instruction = developer_prompt,
                max_output_tokens = 500
            )
        )

        chat_area.insert(tk.END,"AI:","ai")
        chat_area.insert(tk.END,response.text+"\n\n")
    except Exception as e:
        chat_area.insert(tk.END,"Error:"+str(e)+"\n\n")
        chat_area.see(tk.END)

root = tk.Tk()
root.title("Gemini AI Chatbot")
root.geometry("700x550")
root.configure(bg="#F8B2B2")

title = tk.Label(
    root,
    text="Interview Preparation AI Chatbot",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="purple"
)
title.pack(pady=10)


entry = tk.Entry(
    root,
    width=55,
    font=("Segoe UI", 12, "italic"),
    bg="#BBF1D2",              
    fg="black",
    insertbackground="white",
    relief="flat"
)
entry.pack(pady=10)

send= tk.Button(
    root,
    text="Send",
    bg="blue",
    fg="white",
    command=send_msg
)
send.pack(pady=5)

chat_area = scrolledtext.ScrolledText(
     root,
    wrap=tk.WORD,
    font=("Segoe UI", 11, "italic"),
    bg="#40F0ED",             
    fg="black",
    insertbackground="white",
    bd=0
)
chat_area.pack(pady=10)

chat_area.tag_config(
    "user",
    foreground="#E1BEE7",     
    font=("Segoe UI", 12, "bold italic")
)
chat_area.tag_config(
    "ai",
    foreground="#FFFFFF",     
    font=("Segoe UI", 12, "italic")
)

root.mainloop()