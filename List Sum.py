def list_sum(list):
    if list == []:
        return 0
    return list[0] + list_sum(list[1:])

input("Recursion sum - add head to sum of tail until empty. Press ENTER ")
print(" list_sum([1, 2, 3]) =", list_sum([1, 2, 3]))
print(" list_sum([4, 5, 6]) =", list_sum([4, 5, 6]))

list = [int(x) for x in input("Enter 4 numbers separated by spaces: ").split()]
guess = input("What is the sum of " + str(list) + "? ")
input("list_sum adds head to the list_sum(tail) until the list is empty. Press ENTER ")
print(" sum:", list_sum(list), ", your guess:", guess)