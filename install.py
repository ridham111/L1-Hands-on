"""
Install dependencies
"""
import subprocess
import sys

def install_requirements():
    print("Installing requirements...")
    try:
        result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                              check=True, capture_output=True, text=True)
        print(result.stdout)
        print("Installation completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Installation failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

if __name__ == "__main__":
    install_requirements()