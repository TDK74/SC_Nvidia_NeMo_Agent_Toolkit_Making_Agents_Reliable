import os
import subprocess
import time

from pathlib import Path
from dotenv import load_dotenv


load_dotenv()

## ------------------------------------------------------ ##
subprocess.run("pkill -9 -f 'nat serve'", shell = True)
time.sleep(3)

## ------------------------------------------------------ ##
nat_process = subprocess.Popen(["nat", "serve", "--config_file",
                                "./climate_analyzer/src/climate_analyzer/configs/config.yml",
                                "--host", "127.0.0.1", "--port", "8000"],
                                stdout = subprocess.PIPE, stderr = subprocess.PIPE, text = True)

time.sleep(10)

if nat_process.poll() is not None:
    stdout, stderr = nat_process.communicate()
    print("❌ Server crashed!")
    print("\n=== Error Output ===")
    print(stderr[-500 : ])

else:
    print("✅ Server is running in the background!")

## ------------------------------------------------------ ##
ui_path = Path("NeMo-Agent-Toolkit-UI")

if not ui_path.exists():
    print("Cloning NAT UI repository...")
    subprocess.run(["git", "clone", "https://github.com/NVIDIA/NeMo-Agent-Toolkit-UI.git"],
                   check = True)
    print("UI repository cloned")

else:
    print("UI respository already exists!")

## ------------------------------------------------------ ##
print("Installing dependencies...this could take a few minutes")
subprocess.run(["npm", "ci"], cwd = ui_path, check = True)
print("Dependencies installed")

## ------------------------------------------------------ ##
print("Starting UI development server...")
ui_process = subprocess.Popen(["npm", "run", "dev"], cwd = ui_path, stdout = subprocess.PIPE,
                                stderr = subprocess.PIPE, text = True,
                                env = {**os.environ, "NEXT_TELEMETRY_DISABLED": "1"})

time.sleep(30)
print(f"UI started!")

## ------------------------------------------------------ ##
def make_nat_ui_url(port = 3000):
    ip = os.environ['HOSTNAME'].split('.')[0][3 : ]

    url = os.environ['REV_PROXY_BASE_DOMAIN'].format(ip = ip, port = port)

    BOLD = "\033[1m"
    RESET = "\033[0m"

    print(f"{BOLD}NAT UI URL: {url}{RESET}")

    return url

print("Your agent can be accessed at the following URL:\n")
url_proxy = make_nat_ui_url(3000)

## ------------------------------------------------------ ##
print("🛑 Stopping services...")
nat_process.terminate()
nat_process.wait()
# !pkill -f "npm run dev" 2>/dev/null || true
subprocess.run('pkill -f "npm run dev"', shell = True, stderr = subprocess.DEVNULL)
print("✅ Services stopped")
