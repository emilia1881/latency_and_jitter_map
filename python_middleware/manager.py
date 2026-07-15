import tkinter as tk
from tkinter import scrolledtext
import subprocess
import os
from datetime import datetime
import shutil
import requests
import json

class NodeManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Latency & Jitter Node Manager")
        self.root.geometry("600x500")

        self.title_label = tk.Label(root, text="Local OS Pinger Node", font=("Arial", 16, "bold"))
        self.title_label.pack(pady=10)

        self.run_button = tk.Button(root, text="Execute C Backend", command=self.run_c_program, 
                                    bg="darkgreen", fg="white", font=("Arial", 12))
        self.run_button.pack(pady=10)

        self.output_console = scrolledtext.ScrolledText(root, width=65, height=20, bg="black", fg="lightgreen")
        self.output_console.pack(pady=10)
        self.output_console.insert(tk.END, "System ready. Waiting for command...\n")

    def run_c_program(self):
        self.output_console.insert(tk.END, "\n--- Starting Process ---\n")
        
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        c_dir = os.path.join(base_dir, "c_backend")
        c_binary_path = os.path.join(c_dir, "pinger")
        results_file = os.path.join(c_dir, "ping_results.txt")

        try:
            result = subprocess.run([c_binary_path], cwd=c_dir, capture_output=True, text=True, check=True)
            self.output_console.insert(tk.END, result.stdout)
            
            self.manage_log_files(results_file, base_dir)
            
        except Exception as e:
            self.output_console.insert(tk.END, f"Execution Error: {e}\n")
        
        self.output_console.see(tk.END)

    def manage_log_files(self, source_file, base_dir):
        if not os.path.exists(source_file):
            self.output_console.insert(tk.END, "Error: No results file found from C backend.\n")
            return

        with open(source_file, 'r') as f:
            data = f.read()
        
        self.output_console.insert(tk.END, "\n--- Extracted Log Data ---\n")
        self.output_console.insert(tk.END, data)

        # Transmit to Django Server
        self.output_console.insert(tk.END, "\n--- Transmitting to Django Server ---\n")
        lines = data.strip().split('\n')
        for line in lines:
            if "Target:" in line:
                parts = line.split('|')
                ip = parts[0].split(':')[1].strip()
                lat_str = parts[2].split(':')[1].replace('ms', '').strip()
                jitter_str = parts[3].split(':')[1].replace('ms', '').strip()

                payload = {
                    "target": ip,
                    "latency": float(lat_str),
                    "jitter": float(jitter_str)
                }
                try:
                    response = requests.post('http://127.0.0.1:8000/api/submit/', json=payload)
                    self.output_console.insert(tk.END, f"Sent {ip}: {response.json().get('message', 'Success')}\n")
                except requests.exceptions.ConnectionError:
                    self.output_console.insert(tk.END, "Django server is offline. Could not send data.\n")

        # Archive the local file
        date_str = datetime.now().strftime("%Y-%m-%d")
        log_dir = os.path.join(base_dir, "python_middleware", "logs", date_str)
        os.makedirs(log_dir, exist_ok=True)

        timestamp = datetime.now().strftime("%H-%M-%S")
        archive_path = os.path.join(log_dir, f"ping_log_{timestamp}.txt")
        
        shutil.move(source_file, archive_path)
        self.output_console.insert(tk.END, f"\nLogs dynamically archived to:\n{archive_path}\n")
        self.output_console.insert(tk.END, "--- Process Completed ---\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = NodeManagerApp(root)
    root.mainloop()