import subprocess
import os

def test_run():
    # Set environment variables for telemetry
    env = os.environ.copy()
    env["OTEL_SDK_DISABLED"] = "true"
    env["CREWAI_TELEMETRY"] = "0"
    
    print("Starting process...")
    process = subprocess.Popen(
        ["uv", "run", "python", "src/market_research/main.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env
    )
    
    print("Sending domain...")
    stdout, stderr = process.communicate(input="salesforce.com\n")
    
    print("STDOUT:")
    print(stdout)
    print("STDERR:")
    print(stderr)

if __name__ == "__main__":
    test_run()
