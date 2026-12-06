def main():
    for p in (3, 7, 11, 47, 179, 211, 283):
        u = v = 1
        steps = 0
        while True:
            if (70*u*u-2) % p == 0:
                raise AssertionError((p, steps))
            u, v = (4*u+3*v) % p, (5*u+4*v) % p
            steps += 1
            if (u, v) == (1, 1):
                break
            if steps >= p*p:
                raise AssertionError((p, "no return"))
    print("Seven complete native shift-6 prime orbits exclude the exceptional/retained primes.")
if __name__ == "__main__":
    main()
