my_str = "cat"
print("my_str")
try:
    my_str[0] ="b"
except TypeError as error:
    print("error")