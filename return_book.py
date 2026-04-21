from utils import book

def calculate_fine(extra_days):
    fine = 0
    
    for i in range(1, extra_days + 1):
        week = (i // 7) + 1
        daily_fine = 10
        
        for j in range(1, week + 1):
            daily_fine *= j
        
        fine += daily_fine
    
    return fine


def return_book():
    book_name = input("Enter book name to return: ").strip().upper()
    
    if book_name in book:
        if not book[book_name]["available"]:
            
            actual_days = int(input("Enter how many days you kept the book: "))
            allowed_days = book[book_name]["days"]
            
            extra_days = actual_days - allowed_days
            
            if extra_days > 0:
                fine = calculate_fine(extra_days)
                print(f" Late return! Fine = ₹{fine}")
            else:
                print(" Returned on time. No fine.")
            
            book[book_name]["available"] = True
            book[book_name]["student"] = ""
            book[book_name]["days"] = 0
            
            print(" Book returned successfully")
        else:
            print(" This book was not issued")
    else:
        print(" Book not found")
        
        
    