def palindrome():
    s = input()
    s_list = list(s)
    s_list_reverse = s_list[::-1]

    if s_list == s_list_reverse:
        print("Palindrome!")
    else:
        print("Nothing special about this string :(")

if __name__ == "__main__":
    palindrome()