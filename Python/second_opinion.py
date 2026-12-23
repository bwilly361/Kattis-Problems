def second_opinion():
    seconds = int(input())

    hours = seconds // 3600

    minutes = (seconds % 3600) // 60

    remaining_seconds = (seconds % 3600) % 60

    print(f'{hours} : {minutes} : {remaining_seconds}')
    
if __name__ == "__main__":
    second_opinion()