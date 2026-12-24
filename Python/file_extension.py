def file_extension():
    s = input()

    s_list = list(s)

    reverse_list = []

    for i in reversed(s_list):
        if i != '.':
            reverse_list.append(i)
        else:
            reverse_list.append(i)
            break

    reverse_list.reverse()
    
    print(''.join(reverse_list))


if __name__ == "__main__":
    file_extension()