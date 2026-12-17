with open("sample.txt", "r+") as file:
    content=file.read(6)
    print(content)
    cur_pos=file.tell()
    print(cur_pos)
    com_pos=file.seek(0)
    final=file.read()
    print(final)

file.close()

with open("student.txt", "w") as file:
    file.write("Python Full Stack Developer")

with open("student.txt", "r") as file:
    content = file.read()
    print(content)