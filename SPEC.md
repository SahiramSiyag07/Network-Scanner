# Network Scanner - Project Specification

## 1. Project Overview
- **Project Name**: Network Scanner
- **Type**: Cybersecurity Tool
- **Core Functionality**: A Python-based network scanner that detects active devices in a given IP range using ARP requests, retrieves MAC addresses and hostnames, and displays results in a tabular format.
- **Target Users**: Students learning network security, cybersecurity professionals

## 2. Key Features

### 2.1 User Input
- Accept CIDR-based network address (e.g., 192.168.1.0/24)
- Validate input format
- Display network information to user

### 2.2 IP Address Extraction
- Parse CIDR notation to extract all valid host IPs
- Handle various subnet masks (/24, /16, /8, etc.)
- Exclude network and broadcast addresses

### 2.3 ARP Scanning
- Send ARP requests to each IP in the range
- Use Scapy library for packet manipulation
- Detect active devices based on ARP responses

### 2.4 MAC Address Retrieval
- Extract MAC addresses from ARP responses
- Display vendor information (optional)

### 2.5 Hostname Resolution
- Use reverse DNS lookup (socket library)
- Handle devices without hostnames gracefully

### 2.6 Multi-threading
- Implement thread pool for parallel scanning
- Use Queue for thread-safe result storage
- Configurable number of threads

### 2.7 Results Display
- Display in formatted tabular output
- Show: IP Address, MAC Address, Hostname
- Show scan statistics (total hosts, active hosts, scan time)

## 3. Technical Implementation

### 3.1 Required Libraries
- `scapy` - For ARP packet manipulation
- `socket` - For hostname resolution
- `threading` - For multi-threading
- `ipaddress` - For CIDR parsing
- `queue` - For thread-safe results
- `time` - For timing scans

### 3.2 Core Classes/Functions
- `NetworkScanner` class - Main scanner implementation
- `scan_worker()` - Worker function for threads
- `get_mac_vendor()` - Optional MAC vendor lookup
- `display_results()` - Formatted output display

### 3.3 Multi-threading Architecture
- ThreadPool with configurable worker count
- Queue-based task distribution
- Thread-safe result storage

## 4. User Interface

### 4.1 Console Interface
- Clean banner/header display
- Prompt for CIDR input
- Progress indicator during scan
- Formatted results table
- Scan summary statistics

### 4.2 Input Validation
- Validate CIDR format
- Check for valid IP addresses
- Handle edge cases

## 5. Expected Output Format

```
=================================================
          NETWORK SCANNER - Inlighn Tech
=================================================

[*] Enter Network Address (CIDR format): 192.168.1.0/24

[+] Scanning network: 192.168.1.0/24
[+] Number of hosts to scan: 254
[+] Starting scan...

=================================================
    IP Address       MAC Address       Hostname
=================================================
  192.168.1.1      AA:BB:CC:DD:EE:FF  router.local
  192.168.1.5      11:22:33:44:55:66  DESKTOP-PC
  ...
=================================================

[+] Scan Complete!
[+] Total Active Devices: X
[+] Scan Time: X.XX seconds
```

## 6. Edge Cases to Handle
- No active devices found
- Network permission issues (requires admin/root)
- DNS resolution failures
- Invalid input format
- Network timeout handling

## 7. Enhancements (Future)
- OS Detection
- GUI Implementation
- Port Scanning
