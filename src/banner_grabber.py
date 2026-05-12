import socket

def grab_banner(s):
    """
    Attempts to grab the banner from an open port by sending a simple request and reading the response.
    """
    try:
        # Send a simple request to elicit a banner response
        s.sendall(b'HEAD / HTTP/1.0\r\n\r\n')
        banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
        return banner if banner else "No banner retrieved"
    except Exception:
        return "Error grabbing banner"