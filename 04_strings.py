
# Working with strings

# Creating strings
city = "Nairobi"
quote = "Data is the new oil"

print("City:", city)
print("Quote:", quote)

# Indexing: accessing individual characters
county = "Mombasa"

print("\nIndexing:")
print(county[0])   # First character
print(county[-1])  # Last character

# Slicing: extracting part of a string
print("\nSlicing:")
print(county[0:3])  # First three characters
print(county[2:5])  # Characters from index 2 to 4

# Checking the length of a string
print("\nLength:")
print(len(county))

# Common string methods
print("\nString methods:")
print("nairobi".upper())
print("KES".lower())
print("mary wanjiru".title())
print("   Kisumu   ".strip())
print("1,500".replace(",", ""))
print("a,b,c".split(","))

# Joining strings
parts = ["KE", "001"]
print("-".join(parts))

# Practical example: cleaning messy data
raw_city = "   nAIrobi "
raw_amount = "KES 12,500.00"

clean_city = raw_city.strip().title()
clean_amount = float(
    raw_amount.replace("KES", "").replace(",", "").strip()
)

print("\nCleaned data:")
print(clean_city, clean_amount)
