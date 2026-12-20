import sys


def main():
    data = sys.stdin.buffer.read()
    if not data.strip():
        sys.stdout.write("0\n")
        return
    # Python int is arbitrary precision, so the sum stays exact
    # no matter how large the inputs or how many of them there are.
    # Negative even numbers square to a positive value, as required.
    total = sum(n * n for n in map(int, data.split()) if n & 1 == 0)
    sys.stdout.write(str(total) + "\n")


if __name__ == "__main__":
    main()
