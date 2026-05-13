MJ ROYAL | ELITE MOBILE TOOL v3.5
Developed by MJ Royal
A professional-grade mobile security and network utility developed as part of a Bachelor of Science in  Computer Science at Kisii University. This tool demonstrates advanced automation between ADB (User-Space) and Fastboot (Boot-Space) to assist in ethical device recovery.

🚀 Core Features
Multi-Stage Exploit Engine: Automatically detects when ADB commands are blocked by security patches and pivots to Fastboot mode for deeper access.

Advanced State Injection: Uses a unique content insert bypass to flip the device_provisioned flag in the Android database, circumventing standard lock screens.

Integrated Network Scanner: Built-in Nmap functionality to scan local networks for active mobile devices and open ports.

Quiet Luxury UI: A custom-designed dark-themed interface built with CustomTkinter, reflecting the "MJ Royal" brand aesthetic.

🛠️ Technical Implementation
The tool is written in Python and utilizes a modular architecture:

main.py: The GUI controller handling threading and user interaction.

modules/exploits.py: The core engine containing the logic for ADB injection and Fastboot formatting.

bin/: A secure directory containing the necessary binaries for ADB, Fastboot, and Nmap.

📖 Ethical Use & Disclaimer
This project is intended for educational purposes and ethical recovery only. Unauthorized access to mobile devices is illegal. The developer is not responsible for any misuse of this software.

🎓 Academic Context
Institution: Kisii University, Kenya

Course: Bachelor of Science in Computer Science

Focus: Cybersecurity, Mobile Automation, and Python Application Development
