
# Read a file and handle FileNotFoundError and other exceptions
try:
    with open("student.txt","r") as file:
        content=file.read()
        print(content)
except FileNotFoundError:
    print("File not found")
except Exception as e:
    print("Unexpected Error",e)
else:
   print("File read successfully")
finally:
    print("Operation Completed")


# Get student details from the user and write them into a file
try:
    name = input("Enter the name: ")
    mark = input("Enter the mark: ")

    with open("student.txt", "w") as file:
        file.write(name + "\n")
        file.write(mark)

except OSError:
    print("File operation failed!")

except Exception as e:
    print("Unexpected Error:", e)

else:
    print("Data saved successfully")

finally:
    print("File Operation Completed")


# Validate student marks, write data into a file, and read it using w+ mode
try:
    name = input("Enter the name: ")
    mark = int(input("Enter the mark: "))

    if mark < 0 or mark > 100:
        raise ValueError("Enter a valid mark")

    with open("student.txt", "w+") as file:
        file.write(name + "\n")
        file.write(str(mark))

        file.seek(0)
        content = file.read()
        print(content)

except ValueError as e:
    print("Invalid Input:", e)

except OSError:
    print("File operation failed!")

except Exception as e:
    print("Unexpected Error:", e)

else:
    print("Data saved successfully")

finally:
    print("File Operation Completed")


# Handle exceptions using nested try-except blocks
try:
    a = int(input("Enter the 1st number: "))

    try:
        b = int(input("Enter the 2nd number: "))
        c = a / b

    except ZeroDivisionError:
        print("Cannot divide by zero!")

except ValueError:
    print("Invalid Input")

else:
    print(f"Result: {c}")

finally:
    print("Completed")
