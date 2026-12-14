def lst_max(lst):
    if len(lst) == 1:
        return lst[0]
    rest = lst_max(lst[1:])
    return lst[0] if lst[0] > rest else rest

input("Repersive max - compare head to max of tail. Press ENTER ")
print(" lst_max([3, 7, 2]) =", lst_max([3, 7, 2]))
print(" lst_max([8, 1, 5]) =", lst_max([8, 1, 5]))

n = int(input("Enter a number (try 6 or 15): "))
lst = [n, 4, 9, 2]
guess = input("What is the largest in " + str(lst) + "? ")
input("lst_max comparesx head to max of tail at each step. Press ENTER ")
print(" largest:", lst_max(lst), ", your guess:", guess)