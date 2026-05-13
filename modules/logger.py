# Add to your main.py success logic
from modules.logger import log_activity # Assuming your logger has this

def finalize_session(self, serial):
    log_activity(f"DEVICE {serial} - BYPASS SUCCESSFUL - STATUS: OPEN")
    self.log("SESSION LOGGED: Success state saved to MJ_ROYAL_HISTORY.txt")