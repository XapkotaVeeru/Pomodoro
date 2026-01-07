import tkinter as tk
from tkinter import messagebox
import pygame

class PomodoroApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pomodoro Timer 🍅")
        self.root.geometry("400x400")
        self.root.resizable(False, False)

        # Timer variables
        self.seconds = 0
        self.sessions = 0
        self.current_session = 0
        self.running = False
        self.paused = False
        self.work_time = 0
        self.break_time = 0
        self.next_time = None
        self.end_title = ""
        self.end_message = ""

        # UI
        tk.Label(root, text="Pomodoro Timer", font=("Arial", 20)).pack(pady=10)
        self.timer_label = tk.Label(root, text="00:00", font=("Arial", 36))
        self.timer_label.pack(pady=10)
        self.session_label = tk.Label(root, text="Session 0/0", font=("Arial", 14))
        self.session_label.pack(pady=5)

        # Inputs
        frame = tk.Frame(root)
        frame.pack(pady=10)
        tk.Label(frame, text="Work (min):").grid(row=0, column=0)
        self.work_entry = tk.Entry(frame, width=10)
        self.work_entry.insert(0, "25")
        self.work_entry.grid(row=0, column=1)

        tk.Label(frame, text="Break (min):").grid(row=1, column=0)
        self.break_entry = tk.Entry(frame, width=10)
        self.break_entry.insert(0, "5")
        self.break_entry.grid(row=1, column=1)

        tk.Label(frame, text="Sessions:").grid(row=2, column=0)
        self.session_entry = tk.Entry(frame, width=10)
        self.session_entry.insert(0, "4")
        self.session_entry.grid(row=2, column=1)

        # Buttons
        self.start_button = tk.Button(root, text="Start", command=self.start_pomodoro)
        self.start_button.pack(pady=5)
        self.pause_button = tk.Button(root, text="Pause", command=self.pause_timer, state="disabled")
        self.pause_button.pack(pady=5)
        self.resume_button = tk.Button(root, text="Resume", command=self.resume_timer, state="disabled")
        self.resume_button.pack(pady=5)
        self.stop_button = tk.Button(root, text="Stop", command=self.stop_timer, state="disabled")
        self.stop_button.pack(pady=5)

        # Music
        pygame.mixer.init()
        self.music_file = "background.mp3"

    # --- Timer Methods ---
    def start_pomodoro(self):
        try:
            self.work_time = int(self.work_entry.get()) * 60
            self.break_time = int(self.break_entry.get()) * 60
            self.sessions = int(self.session_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
            return

        self.current_session = 1
        self.session_label.config(text=f"Session {self.current_session}/{self.sessions}")
        self.running = True
        self.paused = False
        self.start_button.config(state="disabled")
        self.pause_button.config(state="normal")
        self.stop_button.config(state="normal")
        self.play_music()
        self.start_countdown(self.work_time, "Work Done!", "Take a break 🍵", self.break_time)

    def start_countdown(self, seconds, end_title, end_message, next_time=None):
        self.seconds = seconds
        self.end_title = end_title
        self.end_message = end_message
        self.next_time = next_time
        self.update_timer()

    def update_timer(self):
        if self.running and not self.paused:
            mins = self.seconds // 60
            secs = self.seconds % 60
            self.timer_label.config(text=f"{mins:02d}:{secs:02d}")

            if self.seconds > 0:
                self.seconds -= 1
                self.root.after(1000, self.update_timer)
            else:
                messagebox.showinfo(self.end_title, self.end_message)
                if self.next_time:  # Start break
                    self.start_countdown(self.next_time, "Break Over!", "Back to work 💻")
                else:  # End of break
                    if self.current_session < self.sessions:
                        self.current_session += 1
                        self.session_label.config(text=f"Session {self.current_session}/{self.sessions}")
                        self.start_countdown(self.work_time, "Work Done!", "Take a break 🍵", self.break_time)
                    else:
                        messagebox.showinfo("Completed", "All Pomodoro Sessions Completed 🎉")
                        self.stop_timer()

    def pause_timer(self):
        if self.running:
            self.paused = True
            self.pause_button.config(state="disabled")
            self.resume_button.config(state="normal")

    def resume_timer(self):
        if self.running:
            self.paused = False
            self.pause_button.config(state="normal")
            self.resume_button.config(state="disabled")
            self.update_timer()

    def stop_timer(self):
        self.running = False
        self.paused = False
        self.timer_label.config(text="00:00")
        self.session_label.config(text=f"Session 0/0")
        self.start_button.config(state="normal")
        self.pause_button.config(state="disabled")
        self.resume_button.config(state="disabled")
        self.stop_button.config(state="disabled")
        self.stop_music()

    # --- Music ---
    def play_music(self):
        try:
            pygame.mixer.music.load(self.music_file)
            pygame.mixer.music.play(-1)
        except:
            print("Music file not found!")

    def stop_music(self):
        pygame.mixer.music.stop()

# --- Run App ---
root = tk.Tk()
app = PomodoroApp(root)
root.mainloop()
