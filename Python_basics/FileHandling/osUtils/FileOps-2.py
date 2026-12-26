import os


print("Current Working Directory:", os.getcwd())  # Get current working directory

print("List of files and directories:", os.listdir())  # List files and directories in the current directory
print("File Name: ",__file__)

script_folder = os.path.dirname(os.path.abspath(__file__))
print("Script Folder:", script_folder)  # Get the folder where the script is located
global_path = os.path.abspath(os.path.join(script_folder, "..", "global.txt"))

if os.path.exists(global_path):
    print("File exists:", global_path)
else:
    print("File does not exist:", global_path)