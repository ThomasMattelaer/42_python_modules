import os
import sys
import site


if __name__ == "__main__":

    if 'VIRTUAL_ENV' in os.environ:
        matrix_status = "Welcome to the construct"
        virtual_env = os.path.basename(sys.prefix)
        env_path = sys.prefix
        message = f"""SUCCESS: You're in the isolated environment!
safe to install packages without affecting the global system.\n
Package installation path:
{site.getsitepackages()[0]}"""

    else:
        matrix_status = "You're still plugged in"
        virtual_env = "None detected"
        env_path = ""
        message = """\nWARNING: You're in the global environment!
The machines can see evertything you install.\n
To enter the construct, run:
python -m venv matrix_env
source matrix_env/bin/activate # On Unix
matrix_env\\Scripts\\activate # On Windows
Then run this program again."""

    print(f"MATRIX STATUS: {matrix_status}\n")
    print(f"Current Python: {sys.executable}")
    print(f"Virutal Environment: {virtual_env}")
    if env_path:
        print(f"Environment path: {env_path}")
    print(message)
