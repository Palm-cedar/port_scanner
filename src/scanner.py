import socket
import time
from colorama import Fore, Style, init
from concurrent.futures import ThreadPoolExecutor
from src.banner_grabber import grab_banner


def scan_ports(ip, port):
    """
    Attempts to connect to a specific port on a given IP address and returns whether the port is open or closed.
    IP and port .
    Returns the port number if open, None if closed.
    """
    try:
        # create socket object
        with socket. socket(socket.AF_INET,socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            #  half a second timeout comnnect_ex returns 0 for success
            result = s.connect_ex((ip, port))
            if result == 0:
                return port
    except Exception:
        pass
    return None

def run_scanner(target_ip, start_port, end_port):
    """
    Loops through a range of ports and print open ones.
    """
    print(f"Scanning {target_ip} from port {start_port} to {end_port}...")
    open_ports = []

    for port in range(start_port, end_port + 1 ):
        result = scan_ports(target_ip, port)
        if result:
            print(f"[+] port {port} is OPEN")
            open_ports.append(result)

        return open_ports   
    

def scan_port(ip, port):
    try:
        # Use 'with' to ensure the socket closes automatically
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1.0) # Slightly longer for banners
            result = s.connect_ex((ip, port))
            
            if result == 0:
                # If port is open, try to grab the banner immediately
                banner = grab_banner(s)
                return port, banner
    except Exception:
        pass
    return None, None

def run_scanner(target_ip, start_port, end_port):
    print(f"\n[+] Starting scan on {target_ip}...")
    open_ports = []
    
    for port in range(start_port, end_port + 1):
        port_num, banner = scan_port(target_ip, port)
        if port_num:
            print(f"|-- Port {port_num:5} : OPEN | Banner: {banner}")
            open_ports.append((port_num, banner))
            
    return open_ports  
  
 
def scan_port(ip, port):
    # (Keep your existing scan_port logic here, it stays the same!)
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1.0)
            result = s.connect_ex((ip, port))
            if result == 0:
                banner = grab_banner(s)
                return port, banner
    except:
        pass
    return None, None

def run_scanner(target_ip, start_port, end_port):
    print(f"\n[+] Multi-threaded scan started on {target_ip}...")
    open_ports = []
    
    # We use ThreadPoolExecutor to run many 'scan_port' functions at once
    # 'max_workers=100' means 100 ports are checked simultaneously
    with ThreadPoolExecutor(max_workers=100) as executor:
        # Create a list of ports to scan
        ports = range(start_port, end_port + 1)
        
        # map() sends each port from the list into the scan_port function
        results = executor.map(lambda p: scan_port(target_ip, p), ports)

        for port_num, banner in results:
            if port_num:
                print(f"|-- Port {port_num:5} : OPEN | Banner: {banner}")
                open_ports.append((port_num, banner))
                
    return open_ports



grab_banner

# Initialize colorama
init(autoreset=True)

def scan_port(ip, port, delay=0):
    """
    Scans a port with an optional delay for stealth.
    """
    if delay > 0:
        time.sleep(delay) # Slows down the scan to avoid firewalls
        
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1.0)
            result = s.connect_ex((ip, port))
            if result == 0:
                banner = grab_banner(s)
                return port, banner
    except:
        pass
    return None, None

def run_scanner(target_ip, start_port, end_port, stealth_mode=False):
    # If stealth is ON, we use fewer workers and add a delay
    workers = 5 if stealth_mode else 100
    delay = 0.1 if stealth_mode else 0
    
    print(Fore.CYAN + f"\n[+] Scan started on {target_ip} (Stealth: {stealth_mode})")
    
    open_ports = []
    from concurrent.futures import ThreadPoolExecutor
    
    with ThreadPoolExecutor(max_workers=workers) as executor:
        ports = range(start_port, end_port + 1)
        # We pass the delay into scan_port
        results = executor.map(lambda p: scan_port(target_ip, p, delay), ports)

        for port_num, banner in results:
            if port_num:
                # Green for Open Ports, Yellow for Banners
                print(f"{Fore.GREEN}[+] Port {port_num:5} : OPEN {Style.RESET_ALL}| {Fore.YELLOW}Banner: {banner}")
                open_ports.append((port_num, banner))
                
    return open_ports