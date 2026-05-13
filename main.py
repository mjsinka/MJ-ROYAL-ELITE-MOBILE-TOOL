import customtkinter as ctk
import subprocess
import os
import sys
import threading
from modules.exploits import bypass_frp_logic, clear_passwords, fastboot_hard_reset, deep_flash_bypass

# Correct Pathing for MJ ROYAL structure
BASE_DIR = os.path.dirname(os.path.abspath(sys.argv[0]))
ADB_PATH = os.path.join(BASE_DIR, "bin", "adb.exe")
NMAP_PATH = os.path.join(BASE_DIR, "bin", "nmap.exe")

class MJRoyalElite(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("MJ ROYAL | ELITE MOBILE TOOL v3.5")
        self.geometry("1100x750")
        self.configure(fg_color="#0A0A0B")
        self.purple = "#D033FF"

        # Grid Layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- SIDEBAR (RESTORED) ---
        self.sidebar = ctk.CTkFrame(self, width=280, fg_color="#111", corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        ctk.CTkLabel(self.sidebar, text="MJ ROYAL", font=("Impact", 42), text_color=self.purple).pack(pady=(30, 10))
        
        # Info Box
        self.info_box = ctk.CTkTextbox(self.sidebar, height=120, fg_color="#000", text_color="#00D4FF", font=("Consolas", 11))
        self.info_box.pack(padx=20, pady=10, fill="x")
        self.info_box.insert("0.0", "STATUS: READY\nWAITING FOR COMMAND...")

        # Sidebar Buttons
        ctk.CTkButton(self.sidebar, text="DETECT DEVICE", fg_color=self.purple, hover_color="#B026E0", command=self.manual_detect).pack(pady=10, padx=20, fill="x")
        ctk.CTkButton(self.sidebar, text="NMAP NETWORK SCAN", fg_color="transparent", border_width=1, border_color=self.purple, command=self.run_nmap_thread).pack(pady=5, padx=20, fill="x")

        # --- MAIN PANEL ---
        self.panel = ctk.CTkFrame(self, fg_color="#080808", corner_radius=0)
        self.panel.grid(row=0, column=1, sticky="nsew")
        
        self.console = ctk.CTkTextbox(self.panel, fg_color="#000", text_color="#00FF00", font=("Consolas", 13))
        self.console.pack(pady=20, padx=20, fill="both", expand=True)

        ctk.CTkButton(self.panel, text="EXECUTE FULL BYPASS", fg_color=self.purple, height=60, font=("Inter", 16, "bold"), command=self.start_bypass_thread).pack(pady=20, padx=100, fill="x")

    def log(self, msg):
        self.console.insert("end", f">>> {msg}\n")
        self.console.see("end")

    def manual_detect(self):
        try:
            sn = subprocess.run([ADB_PATH, 'get-serialno'], capture_output=True, text=True).stdout.strip()
            if "unknown" not in sn and sn != "":
                self.log(f"DEVICE ONLINE: {sn}")
                self.info_box.delete("0.0", "end")
                self.info_box.insert("0.0", f"HWID: {sn}\nSTATUS: CONNECTED")
            else:
                self.log("ERROR: No device found via ADB.")
        except Exception as e:
            self.log(f"DETECTION ERROR: {str(e)}")

    def run_nmap_thread(self):
        threading.Thread(target=self.execute_nmap, daemon=True).start()

    def execute_nmap(self):
        self.log("NMAP: Starting Network Discovery...")
        if not os.path.exists(NMAP_PATH):
            self.log("ERROR: nmap.exe not found in /bin folder.")
            return
        # Simple Nmap Ping Scan logic
        res = subprocess.run([NMAP_PATH, "-sn", "192.168.1.0/24"], capture_output=True, text=True).stdout
        self.log(res if res else "NMAP: Scan completed (No hosts found).")

    def start_bypass_thread(self):
        threading.Thread(target=self.run_bypass, daemon=True).start()

    def run_bypass(self):
        self.log("--- STARTING MULTI-STAGE EXPLOIT ---")
        res = bypass_frp_logic()
        for l in res: self.log(l)
        
        if any("DENIED" in l for l in res):
            self.log("[!] ADB BLOCKED. PIVOTING TO FASTBOOT...")
            self.log("[!] Please put device in FASTBOOT mode manually.")
            fb_res = fastboot_hard_reset()
            for l in fb_res: self.log(l)
            
            if any("FAILED" in l for l in fb_res):
                self.log("[!] FASTBOOT LOCKED. ATTEMPTING DEEP FLASH...")
                df_res = deep_flash_bypass()
                for l in df_res: self.log(l)
        else:
            self.log("SUCCESS. REBOOTING...")
            subprocess.run([ADB_PATH, 'reboot'])

if __name__ == "__main__":
    app = MJRoyalElite()
    app.mainloop()