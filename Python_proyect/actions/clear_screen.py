import os


def clear_console():
    # Clears the terminal screen based on the operating system.
    try:
        # 'nt' means Windows; otherwise Unix/Linux/macOS
        os.system("cls" if os.name == "nt" else "clear")
    except Exception:
        # Fallback: print blank lines if system command fails
        print("\n" * 50)
