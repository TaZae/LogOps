# a = 18
# b = 16
#
# # ==, !=, >, <, >=, <=
#
# # take 2 things and returns True or False
#
# print(a > b)
#
# # Logical Operators
# # Not Operator [not] : Reverses the boolean value.  So True becomes False
# # and False becomes True.
#
# is_raining = bool(input("Is it raining?: Leave blank for False.  Type anything for True: "))
#
# is_not_raining = not is_raining
#
# print(f"Is it not raining?: {is_not_raining}")
#
# # And Operator [and] : Operate on 2 boolean values.  Only True if both values are True.
# # otherwise False.
#
# # And Operator Truth Table
# #       a       b       a and b
# #       T       T       T
# #       T       F       F
# #       F       T       F
# #       F       F       F
# # sort of like multiplying where 1 is T and 0 is F
#
# is_raining = True
# is_sunny = True
#
# is_rainbow = is_raining and is_sunny  # T and T  = T
# print(f"There is a rainbow: {is_rainbow}")
#
# # Or Operator [or] : Operates on 2 boolean values.  Only False if both values are False.
# # Otherwise True.
#
# # Or Operator Truth Table
# #       a       b       a or b
# #       T       T       T
# #       T       F       T
# #       F       T       T
# #       F       F       F
#
# has_good_grades = False
# over_18 = False
#
# discount = over_18 or has_good_grades
# print(f"There is a discount: {discount}")
#
# # [not] Truth Table
# #       a       not a
# #       T       F
# #       F       T
#



print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()

temperature = 80
is_raining = True
is_snowing = True
if temperature > 75 and not is_raining:
    print("Wear shorts and a t-shirt!")
else:
    if temperature <= 32 or is_snowing:
        print("Wear a heavy coat and boots!")
    else:
if temperature <= 32:
# TODO: Add a final else that prints "Dress comfortably!"
# TODO: Test with different values:
#       Try: temp=80, raining=False, snowing=False
#       Try: temp=25, raining=False, snowing=True
#       Try: temp=60, raining=True, snowing=False