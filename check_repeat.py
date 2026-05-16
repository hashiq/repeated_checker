collection = ["apple","balloon","Butter"]
unique_checker = []
duplicate_checker =[]
for word in collection[0]:
    for letter in word:
        if letter not in unique_checker:
            unique_checker.append(letter)
        elif letter in unique_checker:
            duplicate_checker.append(letter)
            unique_checker.append(letter)
    for check_both_list in unique_checker:
        if check_both_list ==



print(duplicate_checker)


