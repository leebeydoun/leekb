"""Exercise 7: Cooking time (solution)"""

weight_grams = 2400

# multiplying first keeps every step a whole number: 2400 * 45 // 1000 is 108
total_minutes = weight_grams * 45 // 1000 + 20
print("Total minutes:", total_minutes)

hours = total_minutes // 60
minutes = total_minutes % 60
print("That is", hours, "hours and", minutes, "minutes")
