
import csv

print("===== EMAIL ID GENERATOR =====")

# Take input from user
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
domain = input("Enter email domain (e.g. @students.adu.ac.ae): ")

# File name
filename = "Generated_Email_IDs.csv"

# Generate and save email IDs
with open(filename, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    # CSV column heading
    writer.writerow(["Email ID"])

    # Generate IDs
    for number in range(start, end + 1):
        email = str(number) + domain
        writer.writerow([email])

# Total count
total = end - start + 1

print("\n===== GENERATION COMPLETE =====")
print("Total Email IDs Generated:", total)
print("CSV File Saved As:", filename)
print("Location: Same folder where this Python file is saved.")
print("\nYou can now open the CSV file in Excel.")
