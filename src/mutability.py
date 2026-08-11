num = [1, "two", 3]


def number():
    num.append(4)
    a = num
    return a


def alfha():
    num.append("four")
    b = num
    return b


print("Updated List:", number())
print("Updated List:", alfha())
