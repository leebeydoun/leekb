"""Exercise 7: Tidy the price (solution)"""

text = input("Price: ")
text = text.strip()
# replacing a character with the empty string "" removes it
text = text.replace("£", "")
text = text.replace(",", "")
price = float(text)
print(f"Two of those cost £{price * 2:,.2f}")
