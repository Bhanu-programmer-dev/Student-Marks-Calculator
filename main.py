name = input("Enter student name: ")
marks = []

for i in range(1, 6):
    while True:
        try:
            mark = float(input(f"Enter marks for subject {i} (0-100): "))
            if 0 <= mark <= 100:
                break
        except ValueError:
            pass
        print("Please enter a number from 0 to 100.")
    marks.append(mark)

total = sum(marks)
percentage = total / 5
result = "PASS" if min(marks) >= 35 else "FAIL"

print("\n--- Result ---")
print("Name:", name)
print(f"Total: {total:g} / 500")
print(f"Percentage: {percentage:.2f}%")
print("Result:", result)
