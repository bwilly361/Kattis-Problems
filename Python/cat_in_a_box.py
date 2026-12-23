def cat_in_box():
    h, w, l, c = map(int, input().split())

    volume = h * w * l

    if volume == c:
        print("COZY")
    elif volume > c:
        print("SO MUCH SPACE")
    else:
        print("TOO TIGHT")

if __name__ == '__main__':
    cat_in_box()