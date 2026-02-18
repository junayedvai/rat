import os
import subprocess

def run_script_in_terminal():
    try:
        # Get the absolute path of the directory where this script is located
        script_directory = os.path.dirname(os.path.abspath(__file__))
        script_to_run = os.path.join(script_directory, "CompilerPYtoEXE.py")

        # Change the current directory to the script's directory
        os.chdir(script_directory)

        # Command to open a terminal and run the script
        if os.name == "nt":  # For Windows
            # Use powershell to execute the script
            # Escape double quotes in the path for PowerShell
            script_path_escaped = script_to_run.replace('"', '`"')
            # Use double quotes around the path to handle spaces
            ps_command = f'python "{script_path_escaped}"'
            command = ['Powershell', '-NoExit', '-Command', ps_command]
            subprocess.run(command)
        elif os.name == "posix":  # For Linux/Mac
            # Use default terminal
            command = f'x-terminal-emulator -e "python3 {script_to_run}"'
            subprocess.run(command, shell=True)
        else:
            print("Could not determine the operating system.")

    except PermissionError as e:
        print(f"Permission error: {e}. Make sure you have access to the file or directory.")
    except Exception as e:
        print(f"There was a problem: {e}")

if __name__ == "__main__":
    run_script_in_terminal()
