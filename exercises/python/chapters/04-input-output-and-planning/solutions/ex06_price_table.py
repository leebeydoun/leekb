"""Exercise 6: A price list (solution)"""

tea = 2.4
cake = 3.15
sandwich = 5.5

total = tea + cake + sandwich
# a string inside the braces uses single quotation marks, because the f-string uses double ones
print(f"{'Tea':<10}{tea:>6.2f}")
print(f"{'Cake':<10}{cake:>6.2f}")
print(f"{'Sandwich':<10}{sandwich:>6.2f}")
print(f"{'Total':<10}{total:>6.2f}")
