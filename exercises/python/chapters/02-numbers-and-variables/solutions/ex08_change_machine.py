"""Exercise 8: Change machine (solution)"""

amount = 180

print("50p coins:", amount // 50)
# %= keeps the remainder: the pence the 50p coins didn't cover
amount %= 50
print("20p coins:", amount // 20)
amount %= 20
print("10p coins:", amount // 10)
