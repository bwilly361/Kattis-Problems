def hitastig():
    counter = int(input())
    temps = list(map(int, input().split()))

    #print(temps)

    lowest_temp = min(temps)

    highest_temp = max(temps)

    print(str(highest_temp) + " " + str(lowest_temp))



if __name__ == '__main__':
    hitastig()