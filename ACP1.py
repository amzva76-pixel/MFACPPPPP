# Simple Python script to store and lookup 7 birthdates
birthdays = {
    "Alice": "1990-05-15",
    "Bob": "1988-10-22",
    "Charlie": "1995-01-05",
    "David": "1992-07-30",
    "Eve": "1998-03-12",
    "Frank": "1991-11-20",
    "Grace": "1985-09-08"
}

# Display who we know
print("We know the birthdays of:")
for name in birthdays:
    print("- " + name)

# Lookup a birthday
name_to_lookup = input("\nWhose birthday do you want to look up? ").title()

# Get the birthday or display a default message
birthday = birthdays.get(name_to_lookup, "not found in our database")

print(f"{name_to_lookup}'s birthday is: {birthday}")