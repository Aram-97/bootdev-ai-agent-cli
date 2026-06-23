from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}", end="\n\n")

print(get_file_content("calculator", "main.py"), end="\n\n")
print(get_file_content("calculator", "pkg/calculator.py"), end="\n\n")
print(get_file_content("calculator", "/bin/cat"), end="\n\n")
print(get_file_content("calculator", "pkg/does_not_exist.py"), end="\n\n")
