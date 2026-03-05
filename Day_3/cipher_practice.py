chr_set=[]
for i in range(97,123):
    chr_set.append(chr(i))

my_str = input("Enter string: ")
l = [chr(ord(ch) + 3) if 'a' <= ch <= 'w' else chr(97 + 122%ord(ch)) for ch in my_str]

encrypted = ''.join(l)
print(f"Encrypted string of {my_str} is {encrypted}")