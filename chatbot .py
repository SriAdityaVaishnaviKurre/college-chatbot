import tkinter as tk
from tkinter import messagebox, scrolledtext, simpledialog
import re
import json
import os
import pyttsx3
import time
from threading import Thread

# Constants for styling
BG_COLOR = "#f0f0f0"
BOT_COLOR = "#004aad"
USER_COLOR = "#d9534f"
FONT = ("Arial", 12)
TITLE_FONT = ("Arial", 20, "bold")

class CollegeChatbot:
    def __init__(self, root):
        self.root = root
        self.root.title("College Chatbot")
        self.root.geometry("600x700")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(True, True)

        # Header
        self.header = tk.Label(
            root, text="Aditya Polytechnic College Chatbot", font=TITLE_FONT, bg=BOT_COLOR, fg="white"
        )
        self.header.pack(fill="x", pady=5)

        # Chat window with scrollbar
        self.chat_window = scrolledtext.ScrolledText(
            root, wrap="word", state="disabled", bg="white", fg="black", font=FONT
        )
        self.chat_window.pack(padx=10, pady=10, fill="both", expand=True)

        # Input frame
        self.input_frame = tk.Frame(root, bg=BG_COLOR)
        self.input_frame.pack(fill="x", padx=10, pady=5)

        self.user_input = tk.Entry(self.input_frame, font=FONT)
        self.user_input.pack(side="left", fill="x", expand=True, padx=(0, 5))

        self.send_button = tk.Button(
            self.input_frame, text="Send", font=FONT, bg=BOT_COLOR, fg="white", command=self.handle_message
        )
        self.send_button.pack(side="left", padx=(0, 5))

        self.clear_button = tk.Button(
            self.input_frame, text="Clear", font=FONT, bg=USER_COLOR, fg="white", command=self.clear_chat
        )
        self.clear_button.pack(side="right")

        self.feedback_button = tk.Button(
            self.input_frame, text="Feedback", font=FONT, bg="#ff9800", fg="white", command=self.gather_feedback
        )
        self.feedback_button.pack(side="right", padx=(0, 5))

        # Load FAQs
        self.responses = self.load_faqs()

        # Delay greeting to ensure UI loads first
        self.root.after(1000, self.greet_user)

    def load_faqs(self):
        faq_file = "faqs.json"
        if os.path.exists(faq_file):
            with open(faq_file, "r") as file:
                return json.load(file)
        else:
            return {
                "courses": "Aditya Polytechnic College offers diploma courses in Civil, Mechanical, Electrical, and Computer Engineering.",
                "admission": "Admissions are open from June to August. You can apply online or visit the campus for more details.",
                "fees": "The fee structure varies depending on the course. Please contact the administration office for precise details.",
                "location": "The college is located in Surampalem, Andhra Pradesh.",
                "contact": "You can contact us at +91-9876543210 or email us at info@adityapolytechnic.edu.",
                "hostel": "We provide hostel facilities for both boys and girls with all basic amenities.",
                "placements": "We have a dedicated placement cell that collaborates with top companies to ensure excellent placement opportunities.",
                "transport": "We provide transport facilities covering nearby towns and villages.",
                "events": "Our college organizes various cultural and technical events throughout the year."
            }

    def greet_user(self):
        greeting = "Hello! Welcome to Aditya Polytechnic College Chatbot.\n"
        greeting += "How can I assist you today? Here are some questions you can ask:\n"
        greeting += "\n".join(f"- {q.capitalize()}" for q in self.responses.keys())
        self.display_message("Bot: " + greeting, "left")
        self.speak(greeting)

    def handle_message(self):
        user_query = self.user_input.get().strip()
        if not user_query:
            messagebox.showwarning("Warning", "Please enter a message before sending.")
            return

        self.display_message("You: " + user_query, "right")
        self.user_input.delete(0, tk.END)

        Thread(target=self.process_message, args=(user_query,), daemon=True).start()

    def process_message(self, query):
        self.simulate_typing()
        response = self.get_response(query)
        self.display_message("Bot: " + response, "left")
        self.speak(response)

    def get_response(self, query):
        query = query.lower()
        for key, value in self.responses.items():
            if re.search(key, query):
                return value
        return (
            "I'm sorry, I don't have information on that. Here are some questions you can ask:\n" +
            "\n".join(f"- {q.capitalize()}" for q in self.responses.keys())
        )

    def display_message(self, message, alignment):
        self.chat_window.configure(state="normal")
        self.chat_window.insert("end", message + "\n")
        self.chat_window.configure(state="disabled")
        self.chat_window.yview("end")

    def simulate_typing(self):
        self.display_message("Bot is typing...", "left")
        self.chat_window.update()
        time.sleep(1)
        # Remove the "Bot is typing..." message
        self.chat_window.configure(state="normal")
        self.chat_window.delete("end-2l", "end")
        self.chat_window.configure(state="disabled")

    def clear_chat(self):
        self.chat_window.configure(state="normal")
        self.chat_window.delete("1.0", "end")
        self.chat_window.configure(state="disabled")
        self.greet_user()

    def gather_feedback(self):
        feedback = simpledialog.askstring("Feedback", "Please provide your feedback:")
        if feedback:
            with open("feedback.txt", "a") as file:
                file.write(feedback + "\n")
            messagebox.showinfo("Thank you!", "Your feedback has been recorded.")

    def speak(self, text):
        # Run text-to-speech in a separate thread to avoid blocking the UI and threading issues
        Thread(target=self._speak_thread, args=(text,), daemon=True).start()

    def _speak_thread(self, text):
        engine = pyttsx3.init()
        voices = engine.getProperty("voices")

        # Select a female voice based on index (varies by system)
        female_voice = None
        for voice in voices:
            if "female" in voice.name.lower() or "zira" in voice.name.lower():  # 'Zira' is a common female voice on Windows
                female_voice = voice.id
                break

        if female_voice:
            engine.setProperty("voice", female_voice)
            
        engine.setProperty("rate", 200)  # Adjust speed for better clarity
        engine.say(text)
        engine.runAndWait()

if __name__ == "__main__":
    root = tk.Tk()
    chatbot = CollegeChatbot(root)
    root.mainloop()