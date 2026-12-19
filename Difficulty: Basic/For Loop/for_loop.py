if __name__ == "__main__":
    n = int(input())
    # code here
    for i in range(n):
        print(2 * (i + 1), end=" " if i < n - 1 else "")
