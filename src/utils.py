import socket 
import ipaddress
from datetime import datetime
import os 

def get_target_info(target):
    """
    
    Analyzes the input to determine if it's a domain name or IP, and identifies if it's a private (Local) or public address
    
    """
    try:
        # 1. Tryto resolve if it's a hostname (like google.com)
        target_ip = socket.gethostbyname(target)

        # 2. prase the IP to check its type
        ip_obj = ipaddress.ip_address(target_ip)

        if ip_obj.is_private:
            ip_type = 'Private (Local Network)'
        elif ip_obj.is_loopback:
            ip_type ="Loopback (Your own machine)"
        else:
            ip_type = 'Public (Internet)'

        return target_ip, ip_type  

    except socket.gaierror:
        return None, "Invalid hostname or IP address"
    except ValueError:
        return None, "Invalid IP address format"          

def save_results(target, ip_type, open_ports):
    """
    Saves the scan results to a file in the logs/ directory.
    """
    # Create the logs directory if it doesn't exist
    if not os.path.exists('logs'):
        os.makedirs('logs')
        
    filename = f"logs/scan_{target.replace('.', '_')}.txt"
    
    with open(filename, "a") as f:
        f.write(f"\n--- Scan Report: {datetime.now()} ---\n")
        f.write(f"Target: {target} ({ip_type})\n")
        if open_ports:
            f.write(f"Found {len(open_ports)} open ports:\n")
            for port, banner in open_ports:
                f.write(f"  - Port {port}: {banner}\n")
        else:
            f.write("No open ports found in the scanned range.\n")
        f.write("-" * 40 + "\n")
    
    return filename