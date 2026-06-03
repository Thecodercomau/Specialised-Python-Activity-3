"""
File Handling Operations in Python
Demonstrates various operations on the Sample_File.txt
"""

import os

# File path
file_path = "Sample_File.txt"

print("=" * 60)
print("PYTHON FILE HANDLING OPERATIONS")
print("=" * 60)

# 1. READ ENTIRE FILE CONTENT
print("\n1. READ ENTIRE FILE CONTENT:")
print("-" * 60)
try:
    with open(file_path, 'r') as file:
        content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found!")

# 2. READ FILE LINE BY LINE
print("\n2. READ FILE LINE BY LINE:")
print("-" * 60)
try:
    with open(file_path, 'r') as file:
        line_number = 1
        for line in file:
            print(f"Line {line_number}: {line.rstrip()}")
            line_number += 1
except FileNotFoundError:
    print("File not found!")

# 3. READ ALL LINES INTO A LIST
print("\n3. READ ALL LINES INTO A LIST:")
print("-" * 60)
try:
    with open(file_path, 'r') as file:
        lines = file.readlines()
    print(f"Total lines: {len(lines)}")
    for i, line in enumerate(lines, 1):
        print(f"Line {i}: {line.rstrip()}")
except FileNotFoundError:
    print("File not found!")

# 4. COUNT WORDS AND CHARACTERS
print("\n4. COUNT WORDS AND CHARACTERS:")
print("-" * 60)
try:
    with open(file_path, 'r') as file:
        content = file.read()
    
    word_count = len(content.split())
    char_count = len(content)
    line_count = len(content.splitlines())
    
    print(f"Total characters: {char_count}")
    print(f"Total words: {word_count}")
    print(f"Total lines: {line_count}")
except FileNotFoundError:
    print("File not found!")

# 5. SEARCH FOR A WORD IN THE FILE
print("\n5. SEARCH FOR A WORD IN THE FILE:")
print("-" * 60)
search_word = "code"
try:
    with open(file_path, 'r') as file:
        lines = file.readlines()
    
    found_count = 0
    for i, line in enumerate(lines, 1):
        if search_word.lower() in line.lower():
            found_count += 1
            print(f"Found '{search_word}' in line {i}: {line.rstrip()}")
    
    if found_count == 0:
        print(f"'{search_word}' not found in the file.")
    else:
        print(f"\nTotal occurrences: {found_count}")
except FileNotFoundError:
    print("File not found!")

# 6. WRITE TO A NEW FILE
print("\n6. WRITE TO A NEW FILE:")
print("-" * 60)
new_file = "output.txt"
try:
    with open(file_path, 'r') as infile:
        content = infile.read()
    
    with open(new_file, 'w') as outfile:
        outfile.write("COPIED CONTENT FROM SAMPLE_FILE.TXT\n")
        outfile.write("=" * 50 + "\n\n")
        outfile.write(content)
    
    print(f"Successfully created '{new_file}'")
except FileNotFoundError:
    print("Source file not found!")

# 7. APPEND TO A FILE
print("\n7. APPEND TO A FILE:")
print("-" * 60)
try:
    with open(new_file, 'a') as file:
        file.write("\n\n" + "=" * 50)
        file.write("\nADDED BY APPEND OPERATION\n")
        file.write("This text was appended to the file.")
    
    print(f"Successfully appended text to '{new_file}'")
except FileNotFoundError:
    print("File not found!")

# 8. MODIFY FILE CONTENT (UPPERCASE)
print("\n8. MODIFY FILE CONTENT (CONVERT TO UPPERCASE):")
print("-" * 60)
uppercase_file = "uppercase.txt"
try:
    with open(file_path, 'r') as file:
        content = file.read()
    
    uppercase_content = content.upper()
    
    with open(uppercase_file, 'w') as file:
        file.write(uppercase_content)
    
    print(f"Successfully created '{uppercase_file}' with uppercase content")
    print("\nFirst 200 characters:")
    print(uppercase_content[:200])
except FileNotFoundError:
    print("File not found!")

# 9. FILE INFORMATION
print("\n9. FILE INFORMATION:")
print("-" * 60)
try:
    if os.path.exists(file_path):
        file_size = os.path.getsize(file_path)
        file_created = os.path.getctime(file_path)
        file_modified = os.path.getmtime(file_path)
        
        print(f"File name: {file_path}")
        print(f"File size: {file_size} bytes")
        print(f"File exists: {os.path.exists(file_path)}")
        print(f"Is file: {os.path.isfile(file_path)}")
    else:
        print("File not found!")
except Exception as e:
    print(f"Error: {e}")

# 10. FILTER LINES BY LENGTH
print("\n10. FILTER LINES BY MINIMUM LENGTH (50 characters):")
print("-" * 60)
min_length = 50
try:
    with open(file_path, 'r') as file:
        lines = file.readlines()
    
    long_lines = [line for line in lines if len(line.strip()) >= min_length]
    
    print(f"Lines with {min_length}+ characters:")
    for i, line in enumerate(long_lines, 1):
        print(f"{i}. {line.rstrip()}")
except FileNotFoundError:
    print("File not found!")

# 11. SPLIT FILE INTO WORDS AND SAVE TO NEW FILE
print("\n11. SAVE ALL WORDS TO A NEW FILE:")
print("-" * 60)
words_file = "words.txt"
try:
    with open(file_path, 'r') as file:
        content = file.read()
    
    words = content.split()
    
    with open(words_file, 'w') as file:
        for i, word in enumerate(words, 1):
            file.write(f"{i}. {word}\n")
    
    print(f"Successfully created '{words_file}' with {len(words)} words")
except FileNotFoundError:
    print("File not found!")

print("\n" + "=" * 60)
print("FILE HANDLING OPERATIONS COMPLETED!")
print("=" * 60)
