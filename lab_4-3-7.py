def is_prime(number):
    if number <= 1:
        return False

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False

    return True


for number in range(1, 20):
    if is_prime(number):
        print(number, end=" ")