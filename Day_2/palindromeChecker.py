my_str = input("Enter input sequence: ")

def palindromeChecker(str):
    temp = ""

    for ch in my_str:
        if ch.isalnum():
            temp += ch.lower()

    if temp != temp[::-1]:
        return False
    return True

if palindromeChecker(my_str):
    print(f"{my_str} is Palindrome")
else:
    print(f"{my_str} is not Palindrome")