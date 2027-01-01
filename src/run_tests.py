import subprocess
import sys

def run():
    print("Running pytest...")
    result = subprocess.run([sys.executable, "-m", "pytest"])
    sys.exit(result.returncode)

if __name__ == "__main__":
    run()
