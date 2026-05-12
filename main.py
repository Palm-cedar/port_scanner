from src.scanner import run_scanner
from src.utils import get_target_info, save_results
from colorama import init, Fore


def main():
    print("=== Advance Python Port Scanner ===")

    # Change this:
    user_input = input("Enter target (IP or Domain): ").strip()
    user_input = input("Enter target (IP or Domain): ").strip()

    # use our utility to determine the target info
    target_ip, ip_type = get_target_info(user_input)

    if target_ip is None:
        print(f"[-] Error: {ip_type}")
        return
    
    print(f"[!] Target detected as: {ip_type}")
    print(f"[!]resolved IP: {target_ip}")

    # safety check for user
    if ip_type == "Private (Local Network)":
        confirm = input("This is a private IP address. Are you sure you want to scan it? (yes/no): ")
        if confirm.lower() != "yes":
            print("Scan aborted by user.")
            return
        
    # scan a small range for testing
    run_scanner(target_ip, 1, 1024)

    if target_ip is None:
        print(f"[-] Error: {ip_type}")
        return

    print(f"[!] Target detected as: {ip_type}")
    print(f"[!] Resolved IP: {target_ip}")
    
    # Let's expand the range to see more!
    # Common ports: 21 (FTP), 22 (SSH), 23 (Telnet), 80 (HTTP), 443 (HTTPS)
    start_p = 1
    end_p = 1000 
    
    found_ports = run_scanner(target_ip, start_p, end_p)
    
    # Save the results to a file
    log_file = save_results(target_ip, ip_type, found_ports)
    print(f"\n[+] Scan complete. Results saved to: {log_file}")



init(autoreset=True)

def main():
    print(Fore.MAGENTA + "=== Advanced Python Port Scanner ===")
    user_input = input("Enter target (IP or Domain): ").strip()
    
    target_ip, ip_type = get_target_info(user_input)
    if not target_ip:
        print(Fore.RED + f"[-] Error: {ip_type}")
        return

    print(f"{Fore.BLUE}[!] Type: {ip_type} | IP: {target_ip}")
    
    # NEW: Choose Scan Mode
    print("\nSelect Scan Mode:")
    print("1. Aggressive (Fast, 100 threads, no delay)")
    print("2. Stealth (Slow, 5 threads, 0.1s delay)")
    choice = input("Choice (1/2): ")
    
    stealth = True if choice == "2" else False

    # Expanded range for a real test
    found_ports = run_scanner(target_ip, 1, 1024, stealth_mode=stealth)
    
    log_file = save_results(target_ip, ip_type, found_ports)
    print(Fore.CYAN + f"\n[+] Done. Results saved to: {log_file}")


if __name__ == "__main__":
    main()
