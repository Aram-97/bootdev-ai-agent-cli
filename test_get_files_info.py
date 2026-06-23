from functions.get_files_info import get_files_info

print(get_files_info("calculator", "."), end="\n\n")
print(get_files_info("calculator", "pkg"), end="\n\n")
print(get_files_info("calculator", "/bin"), end="\n\n")
print(get_files_info("calculator", "../"), end="\n\n")
print(get_files_info("calculator", "main.py"), end="\n\n")
