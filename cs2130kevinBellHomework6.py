# Kevin Bell
# Homework 6
# CS 2130
# Dr. Mark Huson
# File: cs2130kevinBellHomework6.py
# 04 - Homework - Using arrays of data 
# This program sorts an array of integers with Bubble Sort, 
# and counts the frequency of each letter in a string.


# Part 1: Bubble Sort Algorithm
def bubble_sort(arr):
    n = len(arr)
    didSwap = True
    for i in range(n):
        if not didSwap:
            break
        didSwap = False
        for j in range(n-1, i, -1):
            if arr[j] < arr[j-1]:
                arr[j], arr[j-1] = arr[j-1], arr[j]
                didSwap = True
    return arr

# Part 2: Counting Letters in a String
def count_letters(input_string):
    letterArray = [0] * 26
    for char in input_string:
        if char.isalpha():
            letterArray[ord(char.upper()) - ord('A')] += 1
    return letterArray

# Main function to execute both parts
def main():
    # Part 1: Sorting integers
    num_elements = int(input("How many integers would you like to sort? "))
    int_array = []
    for _ in range(num_elements):
        int_array.append(int(input("Enter an integer: ")))
    sorted_array = bubble_sort(int_array)
    print("Sorted array:", sorted_array)

    # Part 2: Counting letters
    input_string = input("Please enter your string: ")
    letter_counts = count_letters(input_string)
    print("Letter counts:")

    # Print letters horizontally aligned with counts
    letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    print(' '.join(letters))
    print(' '.join(str(count) for count in letter_counts))

# Execute the main function
if __name__ == "__main__":
    main()
