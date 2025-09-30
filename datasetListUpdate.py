import os

directory = "static/SignFiles" 
file_list = []

for filename in os.listdir(directory):
    if os.path.isfile(os.path.join(directory, filename)):
        file_list.append(os.path.splitext(filename)[0])

# write file names to text file
with open("signDB_meta/sign_list.txt", "w",encoding="utf-8") as f:
    for file_name in file_list:
        f.write(file_name + "\n")
    f.close()


