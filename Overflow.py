try:
    import math

    result = math.exp(1000)
    print(result)

except OverflowError:
    print("Error: Numeric result is too large!")
