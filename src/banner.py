import os
import platform
from datetime import datetime
from colorama import Fore, Style, init

# Initialize Colorama for clean cross-platform coloring (Windows/Linux/Termux)
init(autoreset=True)

def show_banner():
    # Bright & Calm Color Scheme
    primary = Fore.CYAN + Style.BRIGHT
    soft_white = Fore.WHITE + Style.BRIGHT
    calm_gray = Fore.LIGHTBLACK_EX      # Subtle border framework
    text_muted = Fore.WHITE + Style.DIM  # Low-contrast text for non-essential info
    highlight = Fore.YELLOW + Style.BRIGHT

    # Live Data
    current_time = datetime.now().strftime("%H:%M:%S")
    current_year = datetime.now().year

    # Your precise side-by-side Layout (Typo fixed to BANNER)
    banner_art = f"""
    {primary}██████╗  ██████╗ ██████╗ ████████╗
    {primary}██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝
    {primary}██████╔╝██║   ██║██████╔╝   ██║    {soft_white}SCANNER
    {primary}██╔═══╝ ██║   ██║██╔══██╗   ██║       {primary}&
    {primary}██║     ╚██████╔╝██║  ██║   ██║    {soft_white}BANNER
    {primary}╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝    {soft_white}GRABBER
    """

    # 1. Top Decorative Frame
    print(f" {calm_gray}┌────────────────────────────────────────────────────────────┐")
    print(banner_art.rstrip())
    print(f"    {text_muted}Engineered by: {highlight}Palm-cedar {text_muted}• © {current_year}")
    print(f" {calm_gray}├────────────────────────────────────────────────────────────┤")
    
    # 2. Modern Live Status Metrics Panel
    print(f"   {calm_gray}[{primary}★{calm_gray}] {soft_white}OS: {text_muted}{platform.system()} {platform.release()} "
          f"{calm_gray}[{primary}★{calm_gray}] {soft_white}Time: {text_muted}{current_time} "
          f"{calm_gray}[{primary}★{calm_gray}] {soft_white}Core: {text_muted}Python 3")
    print(f" {calm_gray}└────────────────────────────────────────────────────────────┘")
    
    # 3. Informational Footnote Scope Block
    print(f"\n {calm_gray}[{primary}ℹ{calm_gray}] {soft_white}Scope {calm_gray}│ {text_muted}Supports Domains, Single IPs, and Subnets (e.g., 192.168.1.0/24)")
    print(f" {calm_gray}──────────────────────────────────────────────────────────────")

# Execution block for testing directly
if __name__ == "__main__":
    os.system('clear' if os.name == 'posix' else 'cls')
    show_banner()