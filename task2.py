def tuple_operations():
    my_tuple = ('apple', 'banana', 'cherry')
    temp_list = list(my_tuple)
    temp_list.append('orange')
    my_tuple = tuple(temp_list)
    print(my_tuple)

if __name__ == "__main__":
    tuple_operations()
