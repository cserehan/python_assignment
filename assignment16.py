"""Develop an application using file handling to copy the contents of python script into another without including
the comments. Ask the user about the source and destination file names. Print the content of the both the files."""

# Copy Python script without comments

src = input("Enter source file name: ")
dest = input("Enter destination file name: ")

with open(src, 'r') as f:
    lines = f.readlines()

new_lines = []

for line in lines:
    stripped = line.strip()
    if stripped.startswith("#") or stripped == "":
        continue
    if "#" in line:
        line = line.split("#")[0] + "\n"
    new_lines.append(line)

with open(dest, 'w') as f:
    f.writelines(new_lines)

print("\n--- Source File Content ---")
with open(src, 'r') as f:
    print(f.read())

print("\n--- Destination File Content (No Comments) ---")
with open(dest, 'r') as f:
    print(f.read())