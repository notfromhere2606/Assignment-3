nums = []

while True:
    data = input("Enter number (or Enter to quit): ")
    if data == "":
        break
    
    try:
        nums.append(float(data))
    except ValueError:
        print("Invalid entry.")

if nums:
    print(f"Smallest: {min(nums)}")
    print(f"Largest: {max(nums)}")
else:
    print("No data.")