my_list = list()


if __name__ == "__main__":
    n = int(input("Enter the number of elements you want to enter in the list: "))

    for i in range(n):
        ele = input("Enter the particular element you want to insert: ")
        my_list.append(ele)

    print("---------------------------------------------")
    print(my_list)

    my_set = set(my_list)
    output_list = list(my_set)

    print("---------------------------------------------")
    print("After removing duplicate elements, the list is")
    print(output_list)