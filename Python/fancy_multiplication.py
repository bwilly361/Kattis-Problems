def fancy_multiplication():
    x = int(input())
    n = int(input())

    product = 0

    for i in range(x):
        product += n

    print(product)

if __name__ == "__main__":
    fancy_multiplication()