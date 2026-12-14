try:
    def show():
        return show()

    show()

except RecursionError:
    print("Error: Maximum recursion limit reached!")
