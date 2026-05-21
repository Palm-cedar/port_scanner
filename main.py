
import os
from colorama import init, Fore
from src.scanner import run_scanner
from src.utils import get_target_info
from src.banner import show_banner  

# Initialize colorama
init(autoreset=True)

def main():
    # Clear the terminal screen so the banner sits perfectly at the top
    os.system('clear' if os.name == 'posix' else 'cls') 

    # Call your beautiful new banner function created by Palm-cedar
    show_banner() 
    
    # Input prompt
    user_input = input(f"\n{Fore.YELLOW}Enter target (IP or Domain): {Fore.WHITE}").strip()
    
    # Target validation
    target_ip, ip_type = get_target_info(user_input)
    if not target_ip:
        print(Fore.RED + f"[-] Error: {ip_type}")
        return

    print(f"{Fore.BLUE}[!] Type: {ip_type} | IP: {target_ip}")
    
    # Private network safeguard check
    if ip_type == "Private (Local Network)":
        confirm = input(f"{Fore.YELLOW}[!] This is a private IP. Scan anyway? (yes/no): {Fore.WHITE}")
        if confirm.lower() != "yes":
            print(Fore.RED + "[-] Scan aborted by user.")
            return

    # Choose Scan Mode
    print("\nSelect Scan Mode:")
    print(f"{Fore.CYAN}1.{Fore.WHITE} Aggressive (Fast, 100 threads, no delay)")
    print(f"{Fore.CYAN}2.{Fore.WHITE} Stealth (Slow, 5 threads, 0.1s delay)")
    choice = input(f"{Fore.YELLOW}Choice (1/2): {Fore.WHITE}")
    
    stealth = True if choice == "2" else False

    print(f"\n{Fore.CYAN}[*] Starting scan on ports 1-1024...")
    print(f"{Fore.LIGHTBLACK_EX}──────────────────────────────────────────────────────")
    
    # Run scanner (This function scans and should show live outputs)
    found_ports = run_scanner(target_ip, 1, 1024, stealth_mode=stealth)
    
    # ─────────────────────────────────────────────────────
    #  NEW: THE LIVE RESULTS DISPLAY PANEL 
    # ─────────────────────────────────────────────────────
    print(f"\n{Fore.LIGHTBLACK_EX}──────────────────────────────────────────────────────")
    print(f" {Fore.CYAN}[★] FINAL SCAN SUMMARY [★]")
    print(f"{Fore.LIGHTBLACK_EX}──────────────────────────────────────────────────────")
    
    if found_ports:
        print(f"{Fore.GREEN}[+] Scan Complete! Discovered Open Ports:")
        for port in found_ports:
            # Displays open ports in a clean, bright list format
            print(f"    {Fore.GREEN}➔ {Fore.WHITE}Port {Fore.CYAN}{port}{Fore.WHITE} is {Fore.GREEN}OPEN")
    else:
        print(f"{Fore.RED}[- ] Scan Complete. No open ports were found in range 1-1024.")
        
    print(f"{Fore.LIGHTBLACK_EX}──────────────────────────────────────────────────────\n")

if __name__ == "__main__":
    main()