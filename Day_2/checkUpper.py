my_str = input("Enter a string to check if all characters are uppercase: ")
my_str=my_str.strip()
my_str=my_str.replace(" ","")

def check_if_upper(entered_string):
    if entered_string.isalpha():
        for ch in my_str:
            if 'A' <= ch <= 'Z':
                continue
            else:
                return False
        return True
    return False

if check_if_upper(my_str):
    print("String is Uppercase")
else:
    print("String is not Uppercase")