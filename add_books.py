from utils import book

def add():
    book_name = input("Enter book name to add: ").strip().upper()
    
    if book_name in book:
        print("Book already exists")
    else:  
        book[book_name] = {
            "available": True,
            "student": "",
            "days": 0
        }
        print(f"Book Added: {book_name}") 
    

    
    