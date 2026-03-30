import os
import subprocess

def run_vbs_script(script_name):

    script_dir = os.path.dirname(os.path.abspath(__file__))

    vbs_path = os.path.join(script_dir, script_name)
    

    if os.path.exists(vbs_path):

        try:
            subprocess.run(['wscript', vbs_path], check=True)
            print(f"Successfully ran {script_name}")
        except subprocess.CalledProcessError as e:
            print(f"An error occurred while running the VBS script: {e}")
        except FileNotFoundError:
            print("wscript.exe was not found. Make sure you are on a Windows system.")
    else:
        print(f"Error: The VBS script '{script_name}' was not found in the same directory.")

run_vbs_script('Troubleshooter.vbs')
