# Program Name: array_processor.py
# Purpose: Create two lists of random integers, combine them, and remove duplicate values.

import random

def main():
    n = int(input("Enter a positive integer greater than 1: "))

    while n <= 1:
        n = int(input("Please enter a number greater than 1: "))

    array1 = []
    array2 = []

    for _ in range(n):
        array1.append(random.randint(0, 500))
        array2.append(random.randint(0, 500))

    final_array = []

    for num in array1:
        if num not in final_array:
            final_array.append(num)

    for num in array2:
        if num not in final_array:
            final_array.append(num)

    print("\nArray 1:")
    for num in array1:
        print(num)

    print("\nArray 2:")
    for num in array2:
        print(num)

    print("\nFinal Array (No Duplicates):")
    for num in final_array:
        print(num)

main()