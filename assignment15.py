"""Perform the following File Handling Operations:
a) Construct a program that reads a text file and writes its contents into a new text file with the same content,
but in uppercase."""

# Read a file and write content in uppercase to another file

input_file = input("Enter input file name: ")
output_file = input("Enter output file name: ")

with open(input_file, 'r') as f:
    content = f.read()

with open(output_file, 'w') as f:
    f.write(content.upper())

print("Content written in uppercase to", output_file)