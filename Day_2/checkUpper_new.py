my_str = input("Enter a string to check if all characters are uppercase: ")
my_str=my_str.strip()
my_str=my_str.replace(" ","")

def checkUpper(entered_str):
    if entered_str.isalpha():
        for ch in entered_str:
            if 'A' <= ch <= 'Z':
                continue
            else:
                return False
        return True
    return False

if checkUpper(my_str):
    print(f"{my_str} is in upper case")
else:
    print(f"{my_str} is not in upper case")