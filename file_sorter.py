import os
import shutil

path = input("Give the path to the directory you want sorted: ")

list_ = os.listdir(path)

content = []

for file_ in list_:
    if not os.path.isfile(os.path.join(path, file_)):
        continue

    name, ext = os.path.splitext(file_)

    ext = ext[1:]

    if ext == "":
        ext = "no_extension"

    content.append(name + "." + ext)
    
    if os.path.exists(path + "/" + ext):
        shutil.move(path + "/" + file_, path + "/" + ext + "/" + file_)
    else:
        os.makedirs(path + "/" + ext)
        shutil.move(path + "/" + file_, path + "/" + ext + "/" + file_)

if not content:
    print("No files found in the directory.")
else:    
    print("Files sorted: \n " + "\n ".join(content))