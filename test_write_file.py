from functions.write_file import write_file

print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"), end="\n\n")
print(
    write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
    end="\n\n",
)
print(
    write_file("calculator", "/tmp/temp.txt", "this should not be allowed"), end="\n\n"
)
