#BREAK : used to stop the loop completely when a condition is met.

#Example:1
for number in range(1, 10):
    if number==5:
        print("breaking the loop at number 5")

        break
    print("number:", number)


#Example:2 find the first number by 13
for number in range(1, 100):
    if number % 13 == 0:
        print(f"found it! the first number divisible by 13 is {number}.")
        break


    #example:3 find first even number

    number = [1, 3, 2, 7, 5, 9, 8, 11, 14]
                                                                                                   