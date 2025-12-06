import os

directory = '/mnt/c/Users/91703/OneDrive/Desktop/codetrial'

for file in os.listdir(directory):
    if file.endswith('.txt'):
        name, ext = os.path.splitext(file)
        new_file = f"{name}_new{ext}"
        os.rename(os.path.join(directory, file), os.path.join(directory, new_file))  
        print(f"File name replaced with {new_file}")
