# 🔍 Network Scanner

A Python-based network scanner that detects active devices in a local network using ARP requests.

![Python](https://img.shields.io/badge/Python-3.7+-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## 📋 Table of Contents

- [Introduction](#introduction)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [How It Works](#how-it-works)
- [Usage](#usage)
- [Sample Output](#sample-output)
- [Understanding the Code](#understanding-the-code)
- [Troubleshooting](#troubleshooting)
- [Next Steps](#next-steps)
- [License](#license)

---

## 🌟 Introduction

This project is a beginner-friendly network scanner built with Python. It helps you discover all active devices on your local network by sending ARP (Address Resolution Protocol) requests to each IP address in a given range.

**What you'll learn:**
- How network scanning works
- Understanding ARP protocol
- Using Python libraries for network programming
- Multi-threading for parallel operations
- Socket programming basics

---

## ✨ Features

- 🎯 **ARP-based scanning** - Discover active devices using ARP requests
- 📱 **MAC Address retrieval** - Get the MAC address of each device
- 🖥️ **Hostname resolution** - Attempt to resolve device hostnames
- ⚡ **Multi-threading** - Fast parallel scanning
- 📊 **Tabular output** - Clean, formatted results display
- ⏱️ **Scan statistics** - Shows scan time and device count

---

## 🔧 Prerequisites

Before running this project, you need:

1. **Python 3.7 or higher**
   - Download from: https://www.python.org/downloads/

2. **Administrator/Root privileges**
   - Network scanning requires elevated permissions
   - On Windows: Run Command Prompt as Administrator
   - On Linux/Mac: Use `sudo` command

3. **Basic understanding of:**
   - Command line/terminal usage
   - IP addresses and CIDR notation

---

## 📥 Installation

### Step 1: Clone or Download

```
bash
# If using git
git clone https://github.com/yourusername/network-scanner.git
cd network-scanner

# Or simply download the files
```

### Step 2: Install Dependencies

```
bash
# Install the required package
pip install -r requirements.txt
```

That's it! You're ready to scan.

---

## 🧠 How It Works

Understanding the scanning process:

### 1. **User Input**
You provide a network address in CIDR format (e.g., `192.168.1.0/24`)

### 2. **IP Generation**
The script calculates all valid IP addresses in the range:
- `192.168.1.0/24` → 254 usable addresses (192.168.1.1 - 192.168.1.254)

### 3. **ARP Request**
For each IP address, the scanner sends an ARP request:
```
"Who has IP 192.168.1.1? Tell 192.168.1.100"
```

### 4. **Response Handling**
- **Active device**: Responds with its MAC address
- **Inactive device**: No response (timeout)

### 5. **Hostname Lookup**
The scanner attempts reverse DNS lookup to find the hostname

### 6. **Parallel Scanning**
Multiple threads scan different IPs simultaneously for speed

### 7. **Display Results**
All found devices are displayed in a formatted table

---

## 🚀 Usage

### Running the Scanner

```
bash
# Windows (Run as Administrator)
python network_scanner.py

# Linux/Mac (Run with sudo)
sudo python3 network_scanner.py
```

### Interactive Input

```
[*] Enter Network Address (CIDR format): 192.168.1.0/24
[*] Enter number of threads (default 50): 50
```

### Finding Your Network Address

**Windows:**
```
bash
ipconfig
```
Look for "Default Gateway" - usually `192.168.1.1`
Your network is likely `192.168.1.0/24`

**Linux/Mac:**
```
bash
ifconfig
```
or
```
bash
ip addr
```

---

## 📊 Sample Output

```
╔═══════════════════════════════════════════════════════════╗
║         NETWORK SCANNER - Inlighn Tech                   ║
║         Detect Active Devices in Your Network            ║
╚═══════════════════════════════════════════════════════════╝

[*] Enter Network Address (CIDR format): 192.168.1.0/24
[*] Enter number of threads (default 50): 50

[+] Scanning network: 192.168.1.0/24
[+] Number of hosts to scan: 254
[+] Using 50 threads

[+] Starting scan... (This may take a while for large networks)
    Press Ctrl+C to cancel

======================================================================
IP Address        MAC Address       Hostname
======================================================================
192.168.1.1       aa:bb:cc:dd:ee:ff  router.local
192.168.1.5       11:22:33:44:55:66  DESKTOP-PC
192.168.1.10      77:88:99:aa:bb:cc  android-1234
192.168.1.15      dd:ee:ff:11:22:33  iPhone-John
======================================================================

[+] Scan Complete!
[+] Total Active Devices: 4
[+] Scan Time: 3.45 seconds
```

---

## 📖 Understanding the Code

### Key Components

```
network_scanner.py
├── NetworkScanner Class
│   ├── __init__()          # Initialize scanner
│   ├── get_ip_range()      # Generate IP list from CIDR
│   ├── get_hostname()      # Reverse DNS lookup
│   ├── scan_ip()          # Scan single IP via ARP
│   ├── scan_worker()      # Thread worker function
│   └── scan()             # Main scan orchestrator
│
├── Helper Functions
│   ├── print_banner()      # Display program header
│   ├── validate_cidr()    # Check input validity
│   ├── print_results()    # Format output table
│   └── main()             # Entry point
│
└── Key Imports
    ├── scapy.all          # Network packet manipulation
    ├── socket             # Hostname resolution
    ├── ipaddress          # CIDR parsing
    ├── threading          # Multi-threading
    └── queue              # Thread-safe results
```

### CIDR Notation Explained

| CIDR | Total IPs | Usable Hosts | Example |
|------|-----------|--------------|---------|
| /24  | 256       | 254          | 192.168.1.0/24 |
| /16  | 65,536    | 65,534       | 192.168.0.0/16 |
| /8   | 16,777,216| 16,777,214   | 10.0.0.0/8 |

---

## ❓ Troubleshooting

### Common Issues

#### 1. "Permission denied" error
```
[-] Error: Permission denied.
[*] Please run this script as administrator/root.
```
**Solution:** Run your terminal/command prompt as Administrator (Windows) or use `sudo` (Linux/Mac)

#### 2. "No active devices found"
**Possible reasons:**
- No devices are currently powered on
- Your network address might be incorrect
- Firewall blocking ARP requests

**Solution:** 
- Verify your network address using `ipconfig` (Windows) or `ifconfig` (Linux/Mac)
- Make sure devices are actually connected to the network

#### 3. "Module not found" error
```
ModuleNotFoundError: No module named 'scapy'
```
**Solution:** Install the requirements
```
bash
pip install -r requirements.txt
```

#### 4. Very slow scanning
**Solution:** Increase the number of threads when prompted

---

## 🎯 Next Steps

After completing this project, you can:

### Level 1: Enhancements
- [ ] Add MAC vendor lookup (show device manufacturer)
- [ ] Export results to CSV/JSON file
- [ ] Add color-coded output

### Level 2: Intermediate
- [ ] Add port scanning functionality
- [ ] Implement OS detection
- [ ] Add network range presets

### Level 3: Advanced
- [ ] Build a GUI (Tkinter/PyQt)
- [ ] Create a web interface (Flask/Django)
- [ ] Add network mapping visualization

---

## 📝 License

This project is for educational purposes. Use responsibly and only on networks you own or have permission to scan.

---

## 🙏 Acknowledgments

- **Inlighn Tech** - Project inspiration and guidance
- **Scapy Documentation** - Network library reference
- **Python Community** - Resources and support

---

**Happy Scanning! 🔍**
