"""Script to find and print all prime numbers between 1 and 100."""


def ansh_is_prime(number):
    # Numbers less than 2 are not prime by definition
    if number < 2:
        return False
    # Check divisibility up to the square root of the number for efficiency
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def ansh_find_primes(start, end):
    # Collect all prime numbers within the given inclusive range
    prime_numbers = [num for num in range(start, end + 1) if ansh_is_prime(num)]
    return prime_numbers


def ansh_main():
    # Find primes between 1 and 100 and print them to the console
    prime_list = ansh_find_primes(1, 100)
    print("Prime numbers between 1 and 100:")
    print(prime_list)


if __name__ == "__main__":
    ansh_main()
