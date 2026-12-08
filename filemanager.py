import os
import shutil

path = input("Enter Path: ")

for file in os.listdir(path):
    source = os.path.join(path, file)

    # skip folders
    if not os.path.isfile(source):
        continue

    extension = os.path.splitext(file)[1][1:].lower()

    # skip files without an extension
    if not extension:
        continue

    folder = os.path.join(path, extension)
    os.makedirs(folder, exist_ok=True)

    destination = os.path.join(folder, file)
    if os.path.exists(destination):
        print(f"Skipped (already exists): {file}")
        continue

    shutil.move(source, destination)
    print(f"Moved: {file} -> {extension}/")