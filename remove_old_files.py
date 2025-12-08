import os
import datetime

directory = '/mnt/c/Users/91703/OneDrive/Desktop/codetrial'
date = datetime.datetime(2025, 12, 3)

for files in os.listdir(directory):
    filepath = os.path.join(directory, files)          
    if os.path.isfile(filepath) and os.path.getmtime(filepath) < date.timestamp():
        os.remove(filepath)
        print(f"The file {files} is deleted")
