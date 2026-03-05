book_list = [["Java 8",700],["Python Programming for Beginners",500]]
book_list.append(["Angular JS",500])
print(f"Updated Book List {book_list}")
book_list.remove(["Angular JS",500])
print(f"Updated Book List {book_list}")
for book in book_list:
    if book[0] == "Java 8":
        book[1] = 750
def get_len(item):
    return len(item[0])
def get_price(item):
    return item[1]
print(f"Updated Price of Book: ",book_list)


book_list.append(["VueJS",500])
book_list.append(['Programming in Go',200])
print(book_list[0])
print(book_list[1])
print("currently here")
book_list.sort(key = get_len)
minimum_price_book = min(book_list,key=get_price)
maximum_price_book = max(book_list,key=get_price)
print(book_list)
print(f"Minimum Price in Book_List: {minimum_price_book} ")
print(f"Maximum Price in Book_List: {maximum_price_book}")
book_list.sort(key=get_price)