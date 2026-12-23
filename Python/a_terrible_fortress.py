def terrible_fortress():
    num = int(input())

    result = 0

    for x in range(num):
        blaze = int(input())
        result += blaze

    print(result)

if __name__ == '__main__':
    terrible_fortress()