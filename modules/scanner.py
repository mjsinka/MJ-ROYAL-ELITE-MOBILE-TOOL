import subprocess
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FASTBOOT_PATH = os.path.join(BASE_DIR, "bin", "fastboot.exe")

def get_device_data():
    """Detects hardware bridge established in image_4704b5.png."""
    try:
        # Check for device in fastboot mode
        fb_res = subprocess.run([FASTBOOT_PATH, 'devices'], capture_output=True, text=True)
        if fb_res.stdout.strip():
            device_id = fb_res.stdout.split()[0]
            return {"status": "SUCCESS", "details": f"BRIDGE READY: {device_id}"}
        
        return {"status": "OFFLINE", "details": "Waiting for driver confirmation..."}
    except Exception as e:
        return {"status": "ERROR", "details": str(e)}