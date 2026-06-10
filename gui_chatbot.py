from datetime import datetime
import tkinter as tk

def send_message():
    user_message = entry.get()

    chat_box.insert(tk.END, "You: " + user_message + "\n")

    if user_message.lower() == "hi":
        bot_reply = "Hello!"
    elif user_message.lower() == "how are you?":
        bot_reply = "I am fine, thank you for asking."
    elif user_message.lower() == "what is your name?":
        bot_reply = "My name is Chatbot."
    elif user_message.lower() == "time":
        bot_reply = "The current time is " + datetime.now().strftime("%H:%M:%S")
    elif user_message.lower() == "date":
        bot_reply = "Today's date is " + datetime.now().strftime("%Y-%m-%d")
    elif user_message.startswith("add"):
      try:
        parts = user_message.split()
        result = float(parts[1]) + float(parts[2])
        bot_reply = "The result of addition is " + str(result)
      except:
          bot_reply = "please enter valid numbers."
    
    elif user_message.startswith("subtract"):
      try:
        parts = user_message.split()
        result = float(parts[1]) - float(parts[2])
        bot_reply = "The result of subtraction is " + str(result)
      except:
          bot_reply = "please enter valid numbers."
    elif user_message.startswith("multiply"):
      try:
        parts = user_message.split()
        result = float(parts[1]) * float(parts[2])
        bot_reply = "The result of multiplication is " + str(result)
      except:
          bot_reply = "please enter valid numbers."
    elif user_message.startswith("divide"):
      try:
        parts = user_message.split()
        result = float(parts[1]) / float(parts[2])
        bot_reply = "The result of division is " + str(result)
      except:
          bot_reply = "please enter valid numbers."
    elif user_message.lower() == "bye":
        bot_reply = "Goodbye!"
    else:
        bot_reply = "I am sorry, I don't understand that."

    chat_box.insert(tk.END, "Chatbot: " + bot_reply + "\n\n")
    chat_box.see(tk.END)
    with open("chat_history.txt", "a") as file:
        file.write("You: " + user_message + "\n")
        file.write("Chatbot: " + bot_reply + "\n\n")

    entry.delete(0, tk.END)

root = tk.Tk()
root.title("AI Chatbot")
root.geometry("700x600")

chat_box = tk.Text(root, height=25, width=70, font=("Arial", 12))

scrollbar = tk.Scrollbar(root)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

chat_box.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=chat_box.yview)
chat_box.pack(pady=10)

entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(side=tk.LEFT, padx=10)

send_button = tk.Button(root, text="Send", font=("Arial", 12), command=send_message)
send_button.pack(side=tk.LEFT)

root.bind("<Return>", lambda event: send_message())

root.mainloop()