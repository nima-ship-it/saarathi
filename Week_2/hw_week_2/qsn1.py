"""" Day 1: Comprehensions and File Basics
Q1.Five loops, five comprehensions
You are given this data:
prices  = [80, 150, 220, 95, 400]
marks   = [45, 82, 67, 91, 38]
names   = [" ram", "SITA ", "hari", ""]
words   = ["momo", "tea", "momo", "chiya", "tea"]
emails  = ["Sita@Gmail.com", "", "ram@ktm.np", "bad-email"]
Write one comprehension for each task below (no for loops with .append):
1.	Prices above Rs 100 with 13% VAT added, rounded to 2 decimals (list comprehension).
2.	A list of "Pass" or "Fail" for every mark (pass mark is 40). Every item must stay in the list.
3.	Clean names: strip spaces and apply .title(), and drop blank names.
4.	A dictionary mapping each name in names (after cleaning, non-blank only) to its length.
5.	A set of unique words from words, and then one line using any() or all() to check whether every
mark is at least 35.
Bonus: From emails, keep only valid-looking addresses (contain @), in lowercase,
and sort them with sorted(..., key=...) by the length of the address (longest first).
Explain in 2 lines: Why does the if-else go at the front for Task 2, but the if filter
goes at the end for Task 1?"""

# 1
prices  = [80, 150, 220, 95, 400]
marks   = [45, 82, 67, 91, 38]
names   = [" ram", "SITA ", "hari", ""]
words   = ["momo", "tea", "momo", "chiya", "tea"]
emails  = ["Sita@Gmail.com", "", "ram@ktm.np", "bad-email"]

# 2
vat_prices = [round(price * 1.13, 2) for price in prices if price > 100]
print(vat_prices)

# 3
result = ["Pass" if mark >= 40 else "Fail" for mark in marks]
print(result)

# 4
clean_names = [name.strip().title() for name in names if name.strip()]
name_length = {name.strip().title(): len(name.strip()) for name in names if name.strip()}
print(clean_names)
print(name_length)

# 5 (a)
unique_words = {word for word in words}
print(unique_words)

# 5 (b)
check_marks = all(mark >= 35 for mark in marks)
print(check_marks)

# Bonus
valid_emails = sorted(
                [email.lower() for email in emails if "@" in email],
                key=len,
                reverse=True
)

print(valid_emails)

""" Answers:
1. In Task 2, if-else is at the front because we must choose a value "Pass" or "Fail" for every
mark
2. In Task 1, if is at the end because we only include prices greather than 100 and ignore the o
thers"""


