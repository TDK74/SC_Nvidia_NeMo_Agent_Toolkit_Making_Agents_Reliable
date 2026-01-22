import json
import os
import subprocess
import time
import requests

from dotenv import load_dotenv
from ui_manager import ui_manager


load_dotenv()

print("API key loaded: ", "Yes" if os.getenv('NVIDIA_API_KEY') else "No")

## ------------------------------------------------------ ##
time.sleep(2)

nat_process = subprocess.Popen(["nat", "serve", "--config_file", "config.yml", "--host",
                                "127.0.0.1"],
                                stdout = subprocess.PIPE, stderr = subprocess.PIPE, text = True)

time.sleep(25)

## ------------------------------------------------------ ##
response = requests.post("http://localhost:8000/v1/chat/completions",
                        headers = {"Content-Type" : "application/json"},
                        json = {"messages" : [{"role" : "user",
                                                "content" : ("What causes El Niño and how does "
                                                             "it affect global weather?")
                                            }],
                                "stream" : False
                                }
                        )

if response.status_code == 200:
    result = response.json()
    print(result["choices"][0]["message"]["content"])

else:
    print(f"Error: {response.status_code}")
    print(response.text)

## ------------------------------------------------------ ##
ui_manager.start()
ui_manager.show_ui_link()

## ------------------------------------------------------ ##
ui_manager.stop()
nat_process.terminate()
nat_process.wait()
print("✅ Server stopped")
