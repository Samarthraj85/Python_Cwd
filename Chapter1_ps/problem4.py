import os

# Path of the directory you want to list
path = "C:/Users/samar/OneDrive/Desktop/Python"  # Change this path if needed

try:
    # Get list of files and directories in the path
    items = os.listdir(path)
    
    print(f"Contents of directory '{path}':")
    for item in items:
        print(item)

except FileNotFoundError:
    print("❌ The specified directory was not found.")
except PermissionError:
    print("❌ Permission denied to access the directory.")
