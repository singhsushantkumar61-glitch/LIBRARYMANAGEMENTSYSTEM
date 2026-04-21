from utils import book
def issue():
    book_name = input("Enter the book name to issue:").strip().upper()
    
    if book_name in book:
        if book[book_name]["available"]:
            student = input("Enter student name: ")
            days = int(input("Enter number of days: "))
            
            book[book_name]["available"] = False
            book[book_name]["student"] = student
            book[book_name]["days"] = days
            
            print(f" Book issued to {student} for {days} days")
            
            print("\n Late Return Charges:")
            print("Week 1 → ₹10/day")
            print("Week 2 → ₹20/day")
            print("Week 3 → ₹60/day ...")
            
        else:
            print(" Book already issued")
    else:
        print(" Book not found")