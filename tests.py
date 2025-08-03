from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

print("Testing 'get_files_info':")
print("Result for current directory")
print(get_files_info("calculator", "."))
print("")

print("Result for 'pkg' directory")
print(get_files_info("calculator", "pkg"))
print("")

print("Result for '/bin' directory")
print(get_files_info("calculator", "/bin"))
print("")

print("Result for '../' directory")
print(get_files_info("calculator", "../"))
print("")

print("Testing 'get_file_content':")
print("Result for 'main.py' file")
print(get_file_content("calculator", "main.py"))
print("")

print("Result for 'pkg/calculator.py' file")
print(get_file_content("calculator", "pkg/calculator.py"))
print("")

print("Result for '/bin/cat' file")
print(get_file_content("calculator", "/bin/cat"))
print("")

print("Result for 'pkg/does_not_exist.py' file")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
print("")

print("Testing 'write_file':")
print("Result for 'lorem.txt' file")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print("")

print("Result for 'pkg/morelorem.txt' file")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print("")

print("Result for '/tmp/temp.txt' file")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
print("")

print("Testing 'run_python_file':")
print("Result for 'main.py' file")
print(run_python_file("calculator", "main.py"))
print("")

print("Result for 'main.py' file with arguments '[3 + 5]'")
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print("")

print("Result for 'tests.py' file")
print(run_python_file("calculator", "tests.py"))
print("")

print("Result for '../main.py' file")
print(run_python_file("calculator", "../main.py"))
print("")

print("Result for 'nonexistent.py' file")
print(run_python_file("calculator", "nonexistent.py"))
print("")
