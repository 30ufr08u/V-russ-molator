import tkinter as tk
from tkinter import ttk
import random

# Safe educational simulator: it does not scan, modify, encrypt, or delete real files.

class VirusSimulator:
    def __init__(self, root):
        self.root = root
        root.title("Windows Virus Simulator — SAFE DEMO")
        root.geometry("650x460")
        root.resizable(False, False)
        root.configure(bg="#101820")

        tk.Label(root, text="VIRUS SIMULATOR", font=("Segoe UI", 22, "bold"),
                 fg="#ff5252", bg="#101820").pack(pady=(18, 2))
        tk.Label(root, text="SAFE EDUCATIONAL DEMO • No real files are accessed",
                 font=("Segoe UI", 10), fg="#b8c7d9", bg="#101820").pack()

        self.status = tk.Label(root, text="Ready to run a simulated scan",
                               font=("Segoe UI", 12), fg="#ffffff", bg="#101820")
        self.status.pack(pady=(22, 10))

        self.progress = ttk.Progressbar(root, length=550, mode="determinate", maximum=100)
        self.progress.pack(pady=5)

        self.log = tk.Text(root, height=12, width=74, bg="#071018", fg="#9ee7b5",
                           insertbackground="white", relief="flat", font=("Consolas", 9))
        self.log.pack(padx=22, pady=15)
        self.log.insert("end", "[SAFE] Simulator started. No files will be accessed.\n")
        self.log.configure(state="disabled")

        self.button = tk.Button(root, text="START SIMULATED SCAN", command=self.start,
                                bg="#d93636", fg="white", activebackground="#a82020",
                                activeforeground="white", font=("Segoe UI", 11, "bold"),
                                relief="flat", padx=18, pady=10)
        self.button.pack()

        tk.Label(root, text="All detections and alerts are fictional.",
                 font=("Segoe UI", 9), fg="#91a2b5", bg="#101820").pack(pady=10)
        self.running = False

    def add_log(self, message):
        self.log.configure(state="normal")
        self.log.insert("end", message + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def start(self):
        if self.running:
            return
        self.running = True
        self.button.configure(state="disabled")
        self.progress["value"] = 0
        self.log.configure(state="normal")
        self.log.delete("1.0", "end")
        self.log.configure(state="disabled")
        self.add_log("[SAFE] Starting fictional scan...")
        self.status.configure(text="Simulating scan...")
        self.step(0)

    def step(self, value):
        if value > 100:
            self.status.configure(text="Simulation complete — no changes made")
            self.add_log("[SAFE] Finished. No real threats were searched for.")
            self.add_log("[SAFE] No files were opened, changed, encrypted, or deleted.")
            self.button.configure(state="normal", text="RUN AGAIN")
            self.running = False
            return

        self.progress["value"] = value
        if value in (10, 30, 50, 70, 90):
            messages = {
                10: "Checking simulated startup entries...",
                30: "Reviewing fictional process list...",
                50: "Checking demo memory indicators...",
                70: "Reviewing sample threat signatures...",
                90: "Preparing demo report..."
            }
            self.add_log("[DEMO] " + messages[value])
        if value == 70:
            self.add_log("[DEMO] Example warning: Suspicious-looking item (fictional)")
        self.root.after(90, lambda: self.step(value + 2))

if __name__ == "__main__":
    window = tk.Tk()
    app = VirusSimulator(window)
    window.mainloop()
