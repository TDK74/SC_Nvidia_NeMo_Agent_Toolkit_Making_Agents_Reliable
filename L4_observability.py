import os
import subprocess
import sys
import time

from dotenv import load_dotenv
from IPython.display import HTML, display


load_dotenv()

print("API key set:", "Yes" if os.getenv('NVIDIA_API_KEY') else "No")

## ------------------------------------------------------ ##
phoenix_process = subprocess.Popen(["phoenix", "serve"], stdout = subprocess.PIPE,
                                   stderr = subprocess.PIPE, text = True)

print("Starting Phoenix...")
start_time = time.time()

while time.time() - start_time < 3:
    line = phoenix_process.stdout.readline()

    if line:
        print(line.strip())

print("\n✅ Phoenix is running silently in the background!")

## ------------------------------------------------------ ##
html = """
    <div style="padding: 15px; background-color: #e8f4f8; border-radius: 8px; margin: 10px 0;">
        <h4 style="margin: 0 0 10px 0;">🔍 Phoenix Observability Dashboard</h4>
        <p>Click the button to open Phoenix (it will auto-detect the correct URL):</p>
        <button onclick="
            var url = window.location.origin.replace(/p\\d+/, 'p6006');
            window.open(url, '_blank');
        " style="padding: 10px 20px; background-color: #0066cc; color: white; border: none; \
            border-radius: 4px; cursor: pointer; font-size: 14px;">
            🚀 Open Phoenix UI
        </button>
        <p style="margin-top: 10px; font-size: 12px; color: #666;">
            If the link doesn't work, manually replace the port in your browser URL from p8888 \
            to p6006
        </p>
    </div>
    """

display(HTML(html))

## ------------------------------------------------------ ##
queries = ["What is the warming rate for Canada?",
            "What is the second coldest year in the dataset?",
            "Which country has the most weather stations in our data?"]

## ------------------------------------------------------ ##
config_file_path = "climate_analyzer/src/climate_analyzer/configs/config.yml"

for query in queries:
    print(f"\nRunning: {query}")
    # !nat run --config_file {config_file_path} --input "$query"
    # subprocess.run(f'nat run --config_file {config_file_path} --input "{query}"', shell = True,
    #                 check = True)
    subprocess.run(["nat", "run", "--config_file", config_file_path, "--input", query],
                    check = True)
    print("-" * 60)

## ------------------------------------------------------ ##
config_updated_file_path = "climate_analyzer/src/climate_analyzer/configs/config_updated.yml"

for query in queries:
    print(f"\nRunning: {query}")
    # !nat run --config_file {config_updated_file_path} --input "{query}"
    # subprocess.run(f'nat run --config_file {config_updated_file_path} --input "{query}"',
    #                 shell = True, check = True)
    subprocess.run(["nat", "run", "--config_file", config_updated_file_path, "--input", query],
                    check = True)
    print("-" * 60)

## ------------------------------------------------------ ##
phoenix_process.terminate()
phoenix_process.wait()
print("✅ Phoenix stopped")
