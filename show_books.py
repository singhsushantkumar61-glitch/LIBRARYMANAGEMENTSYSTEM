from utils import book
def show():
    book_name = input("Enter the book name to show:").strip().upper()
    if len(book) == 0: 
        print("Book is not available")
    else:
        
         for name, details in book.items():
            status = "Available" if details["available"] else "Issued"
            print(f"{name} → {status}")
        