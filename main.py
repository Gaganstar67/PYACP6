# Swimming Pool Entry Checker

print("=== Swimming Pool Entry Checker ===")
print("Answer 3 quick questions and I will check which pool areas you can use!\n")

age        = int(input("How old are you? "))
can_swim   = input("Can you swim 25 metres? (yes / no): ").strip().lower()
adult_here = input("Is an adult with you? (yes / no): ").strip().lower()

print()
print("=== Entry Decision ===")
print("-" * 35)

# Topic 1 -- if-elif-else: classify the age group
if age < 4:
    print("Age group   : Toddler")
elif age < 12:
    print("Age group   : Child")
elif age < 18:
    print("Age group   : Teen")
else:
    print("Age group   : Adult")

# Topic 2 -- AND operator: can swim AND adult is present
if can_swim == "yes" and adult_here == "yes":
    print("Deep pool   : Allowed - you can swim and an adult is with you.")

# Topic 3 -- OR operator: under 12 OR cannot swim
if age < 12 or can_swim == "no":
    print("Shallow end : Stay in the shallow end today.")

# Topic 4 -- NOT operator: adult is NOT present
if not (adult_here == "yes"):
    print("Reminder    : No adult with you - tell the lifeguard.")

# Topic 5 -- Combining AND + OR + NOT together
if can_swim != "yes" and can_swim != "no":
    print("Best plan   : Input error - please answer the swimming question with yes or no.")
elif can_swim == "yes" and adult_here == "yes" and not (age < 12):
    print("Best plan   : Full access - enjoy both the deep pool and shallow end safely!")
elif (age < 12 or can_swim == "no") and adult_here == "yes":
    print("Best plan   : Stay in the shallow end with your adult and practice swimming!")
elif not (adult_here == "yes") and can_swim == "yes":
    print("Best plan   : Check in with the lifeguard first before entering the pool.")
else:
    print("Best plan   : Please stay in the shallow end and ask the lifeguard for help.")

print()
print("Check complete! Have a safe swim!")