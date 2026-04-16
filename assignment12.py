"""Design a function that accepts sequence of lines as input and prints the lines after making
all characters in the sentence capitalized. Suppose the following input is supplied to the
program:
Practice makes perfect
Then, the output should be: PRACTICE MAKES PERFECT"""

# Function to capitalize input lines

def capitalize_lines():
    while True:
        try:
            line = input()
            if line == "":
                break
            print(line.upper())
        except EOFError:
            break

# Call function
capitalize_lines()