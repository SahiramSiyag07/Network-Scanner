#!/usr/bin/env python3
"""
Network Scanner
A Python-based network scanner that detects active devices in a given IP range.
Uses ARP requests to identify active hosts, retrieves MAC addresses and hostnames.
"""

import scapy.all as scapy
import socket
import ipaddress
import threading
import queue
import time
import sys
from datetime import datetime


class NetworkScanner:
    """Network Scanner class for scanning active devices in a network."""
    
    def __init__(self, network_cidr, max_threads=50):
        """
        Initialize the network scanner.
        
        Args:
            network_cidr: Network address in CIDR format (e.g., 192.168.1.0/24)
            max_threads: Maximum number of threads for parallel scanning
        """
        self.network_cidr = network_cidr
        self.max_threads = max_threads
        self.network = ipaddress.ip_network(network_cidr, strict=False)
        self.results_queue = queue.Queue()
        self.active_devices = []
        self.scan_start_time = None
        self.scan_end_time = None
        
    def get_ip_range(self):
        """
        Extract all valid host IPs from the CIDR network.
        
        Returns:
            List of IP addresses (excluding network and broadcast addresses)
        """
        # Get all hosts (excludes network and broadcast addresses)
        hosts = list(self.network.hosts())
        return hosts
    
    def get_hostname(self, ip):
        """
        Perform reverse DNS lookup to get hostname.
        
        Args:
            ip: IP address string
            
        Returns:
            Hostname or 'N/A' if resolution fails
        """
        try:
            hostname, _, _ = socket.gethostbyaddr(str(ip))
            return hostname
        except (socket.herror, socket.gaierror, socket.timeout):
            return 'N/A'
    
    def create_arp_request(self, ip):
        """
        Create an ARP request packet for a specific IP.
        
        Args:
            ip: IP address to scan
            
        Returns:
            ARP request packet
        """
        return scapy.ARP(pdst=str(ip))
    
    def create_broadcast_packet(self):
        """
        Create a broadcast Ethernet frame with ARP request.
        
        Returns:
            Ethernet frame with ARP request
        """
        return scapy.Ether(dst="ff:ff:ff:ff:ff:ff") / scapy.ARP(pdst="")
    
    def scan_ip(self, ip):
        """
        Scan a single IP address using ARP request.
        
        Args:
            ip: IP address to scan
        """
        try:
            # Create ARP request packet
            arp_request = self.create_arp_request(ip)
            
            # Create broadcast packet
            broadcast = self.create_broadcast_packet()
            
            # Send ARP request and receive response
            answered_list = scapy.srp(broadcast / arp_request, 
                                      timeout=1, 
                                      verbose=False)[0]
            
            if answered_list:
                for sent, received in answered_list:
                    # Get MAC address and hostname
                    mac_address = received.hwsrc
                    hostname = self.get_hostname(received.psrc)
                    
                    # Store result
                    self.results_queue.put({
                        'ip': received.psrc,
                        'mac': mac_address,
                        'hostname': hostname
                    })
        except Exception as e:
            # Silently handle exceptions for individual scans
            pass
    
    def scan_worker(self, ip_queue):
        """
        Worker function for thread-based scanning.
        
        Args:
            ip_queue: Queue containing IP addresses to scan
        """
        while not ip_queue.empty():
            try:
                ip = ip_queue.get_nowait()
                self.scan_ip(ip)
                ip_queue.task_done()
            except queue.Empty:
                break
            except Exception as e:
                pass
    
    def scan(self):
        """
        Perform network scan using multi-threading.
        
        Returns:
            List of active devices with IP, MAC, and hostname
        """
        # Get list of IPs to scan
        ip_list = self.get_ip_range()
        total_hosts = len(ip_list)
        
        print(f"\n[+] Scanning network: {self.network_cidr}")
        print(f"[+] Number of hosts to scan: {total_hosts}")
        print(f"[+] Using {self.max_threads} threads\n")
        
        # Create IP queue
        ip_queue = queue.Queue()
        for ip in ip_list:
            ip_queue.put(ip)
        
        # Record start time
        self.scan_start_time = time.time()
        
        # Create and start threads
        threads = []
        for _ in range(self.max_threads):
            thread = threading.Thread(target=self.scan_worker, args=(ip_queue,))
            thread.daemon = True
            thread.start()
            threads.append(thread)
        
        # Wait for all threads to complete
        ip_queue.join()
        
        # Record end time
        self.scan_end_time = time.time()
        
        # Collect results
        while not self.results_queue.empty():
            self.active_devices.append(self.results_queue.get())
        
        # Sort results by IP address
        self.active_devices.sort(key=lambda x: ipaddress.ip_address(x['ip']))
        
        return self.active_devices
    
    def get_scan_duration(self):
        """
        Get the duration of the scan.
        
        Returns:
            Scan duration in seconds
        """
        if self.scan_start_time and self.scan_end_time:
            return self.scan_end_time - self.scan_start_time
        return 0


def print_banner():
    """Print the program banner."""
    banner = """
╔═══════════════════════════════════════════════════════════╗
║         NETWORK SCANNER - Inlighn Tech                   ║
║         Detect Active Devices in Your Network            ║
╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def validate_cidr(cidr):
    """
    Validate CIDR notation input.
    
    Args:
        cidr: CIDR notation string
        
    Returns:
        True if valid, False otherwise
    """
    try:
        ipaddress.ip_network(cidr, strict=False)
        return True
    except ValueError:
        return False


def print_results(devices, duration):
    """
    Print scan results in a formatted table.
    
    Args:
        devices: List of active devices
        duration: Scan duration in seconds
    """
    # Print table header
    print("\n" + "=" * 70)
    print(f"{'IP Address':<18}{'MAC Address':<20}{'Hostname':<30}")
    print("=" * 70)
    
    # Print each device
    for device in devices:
        ip = device['ip']
        mac = device['mac']
        hostname = device['hostname']
        print(f"{ip:<18}{mac:<20}{hostname:<30}")
    
    print("=" * 70)
    
    # Print scan summary
    print(f"\n[+] Scan Complete!")
    print(f"[+] Total Active Devices: {len(devices)}")
    print(f"[+] Scan Time: {duration:.2f} seconds")
    print()


def main():
    """Main function to run the network scanner."""
    # Print banner
    print_banner()
    
    # Get network input from user
    while True:
        try:
            network_cidr = input("[*] Enter Network Address (CIDR format): ").strip()
            
            if not network_cidr:
                print("[-] Error: Please enter a network address.")
                continue
                
            if not validate_cidr(network_cidr):
                print("[-] Error: Invalid CIDR format. Please use format like 192.168.1.0/24")
                continue
                
            # Validate that we have root privileges (for scapy)
            break
            
        except KeyboardInterrupt:
            print("\n\n[!] Scan cancelled by user.")
            sys.exit(0)
        except EOFError:
            sys.exit(0)
    
    # Get number of threads
    while True:
        try:
            threads_input = input("[*] Enter number of threads (default 50): ").strip()
            if not threads_input:
                max_threads = 50
                break
            max_threads = int(threads_input)
            if max_threads > 0:
                break
            print("[-] Error: Number of threads must be positive.")
        except ValueError:
            print("[-] Error: Please enter a valid number.")
        except KeyboardInterrupt:
            print("\n\n[!] Scan cancelled by user.")
            sys.exit(0)
    
    print("\n[+] Starting scan... (This may take a while for large networks)")
    print("    Press Ctrl+C to cancel\n")
    
    # Create scanner and perform scan
    try:
        scanner = NetworkScanner(network_cidr, max_threads)
        devices = scanner.scan()
        
        # Get scan duration
        duration = scanner.get_scan_duration()
        
        # Print results
        if devices:
            print_results(devices, duration)
        else:
            print("\n[!] No active devices found on the network.")
            print("[*] Possible reasons:")
            print("    - No devices are currently active")
            print("    - Network permission issues (try running as administrator)")
            print("    - Invalid network address")
            
    except KeyboardInterrupt:
        print("\n\n[!] Scan cancelled by user.")
        sys.exit(0)
    except PermissionError:
        print("\n[-] Error: Permission denied.")
        print("[*] Please run this script as administrator/root.")
        sys.exit(1)
    except Exception as e:
        print(f"\n[-] Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
