s = input()

s_list = list(s)

new_list = []

for x in s_list:
    if x.isalpha():
        if x.isupper():
            x = x.lower()
            new_list.append(x)
        else:
            x = x.upper()
            new_list.append(x)
    else:
        new_list.append(x)

print(''.join(new_list))

