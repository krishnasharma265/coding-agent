# from fastapi import FastAPI
# from database.connection import db_init


# db_init()
# app=FastAPI()


from tools.filesystem import (
    list_directory,
    read_file,
    write_file,
    create_directory,
    get_file_info,
    get_file_tree
)
from security.path_validator import validate_path

print(validate_path(""))

# print(create_directory("","krishna"))

# print(write_file(
#     "hello.py",
#     "print('Hello Agent')"
# ))

print(list_directory("."))
print(get_file_tree("."))

# print(read_file("hello.py"))

# print(read_file("../.env"))

