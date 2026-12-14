import sys
"""
# Validating numbers of arguments
print(len(sys.argv))
if len(sys.argv) == 2:
    print("Number of lines to print:", sys.argv[1])
else:
    print("Error: Please provide a single argument representing the number of lines.")
"""
# file handling
if len(sys.argv) != 2:
        print("Error: please provide exact one filename")
elif not sys.argv[1].endswith(".py"):
        print("Error: Please provide a valid Python file with a .py extension.")
else:
        print(sys.argv[1])
# opening the file and reading of lines
        try:
                with open(sys.argv[1]) as file:
                        print("File opened successfully!")
                        count = 0
                        for line in file:
                        # This handles blank spaces
                                if line.strip() == "":
                                        continue
                        # This handles whitespaces and comment. it skips them on encounter
                                if line.strip().startswith("#"):
                                        continue
                                count += 1
                        print(count)
                        print(line)
        except FileNotFoundError:
                print("Error: File not found. Please provide a valid filename.")
        
