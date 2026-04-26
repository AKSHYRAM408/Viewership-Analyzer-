import subprocess
import os
import sys

def run_step(command, description):
    print(f"\n>>> Running: {description}...")
    try:

        venv_python = os.path.join("venv", "Scripts", "python.exe")
        if not os.path.exists(venv_python):
            venv_python = "python" # fallback

        result = subprocess.run([venv_python] + command, check=True, text=True)
        print(f">>> Success: {description}")
    except subprocess.CalledProcessError as e:
        print(f">>> Error during {description}: {e}")
        sys.exit(1)

def main():

    run_step(["data/data_generator.py"], "Data Generation")

    run_step(["models/trainer.py"], "Model Training")

    print("\nProject setup complete. You can now start the API with: .\\venv\\Scripts\\python.exe -m uvicorn api.main:app --reload")

if __name__ == "__main__":
    main()
