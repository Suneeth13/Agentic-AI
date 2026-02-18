import pygetwindow as gw
import subprocess
import time
import os
import webbrowser

# Map browser names to their executable paths and arguments
BROWSERS = {
    "chrome": [r"C:\Program Files\Google\Chrome\Application\chrome.exe", "--new-tab"],
    "edge": [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", "--new-tab"]
}

# Keep track of which browsers have already triggered Gmail opening
triggered = {browser: False for browser in BROWSERS}


def detect_browser_windows():
    """
    Returns a list of all current window titles in lowercase.
    """
    return [w.title.lower() for w in gw.getAllWindows() if w.title]


def open_gmail(browser_name):
    """
    Opens Gmail in the specified browser if executable exists,
    otherwise opens it in the default browser.
    """
    exe_args = BROWSERS.get(browser_name)
    if exe_args and os.path.exists(exe_args[0]):
        subprocess.Popen(exe_args + ["https://mail.google.com"])
    else:
        print(f"{browser_name} executable not found, opening default browser instead.")
        webbrowser.open("https://mail.google.com")


def agent_loop():
    """
    Main loop to monitor browser windows and open Gmail when a browser window is detected.
    """
    print("Agentic AI running... monitoring browser windows.")
    while True:
        titles = detect_browser_windows()
        for browser in BROWSERS:
            # Check if browser is open
            if any(browser in title for title in titles):
                if not triggered[browser]:
                    print(f"{browser} window detected! Opening Gmail in the same browser...")
                    open_gmail(browser)
                    triggered[browser] = True
            else:
                triggered[browser] = False
        time.sleep(2)


if __name__ == "__main__":
    agent_loop()
