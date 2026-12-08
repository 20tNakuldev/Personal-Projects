class Book:
    def __init__(self, title, copies):
        self.title = title
        self.copies = copies

class Member:
    def __init__(self, name, limit = 3):
        self.name = name
        self.limit = limit
        self.borrowed = []

    def can_borrow(self):
        return len(self.borrowed) < self.limit

class StaffMember(Member):
    def __init__(self, name, department):
        super().__init__(name, 5)
        self.department = department

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book):
        self.books[book.title] = book

    def add_member(self, member):
        self.members[member.name] = member

    def lend(self, title, name):
        if title not in self.books or name not in self.members:
            return False
        book = self.books[title]
        member = self.members[name]
        
        if book.copies == 0 or not member.can_borrow() or title in member.borrowed:
            return False
            
        book.copies -= 1
        member.borrowed.append(title)
        return True

    def give_back(self, title, name):
        if name not in self.members:
            return False
        member = self.members[name]
        
        if title not in member.borrowed:
            return False
            
        member.borrowed.remove(title)
        self.books[title].copies += 1
        return True
            
if __name__ == "__main__":
    my_lib = Library()
    my_lib.add_book(Book("Python Crash Course", 3))
    my_lib.add_member(Member("Alice"))

    print("Welcome to the Mini Library System!")
    print("Available commands: borrow, return, exit")

    while True:
        act = input("\nWhat would you like to do? ").strip().lower()
        
        if act == "exit":
            print("Exiting the library system. Goodbye!")
            break
            
        elif act == "borrow":
            user_name = input("Enter your name (e.g., Alice): ")
            book_title = input("Enter book title: ")
            
            if my_lib.lend(book_title, user_name):
                print(f"Success! {user_name} borrowed '{book_title}'.")
            else:
                print("Error: Cannot borrow book. (Check limits, stock, or spelling)")
                
        elif act == "return":
            user_name = input("Enter your name: ")
            book_title = input("Enter book title: ")
            
            if my_lib.give_back(book_title, user_name):
                print(f"Success! {user_name} returned '{book_title}'.")
            else:
                print("Error: Cannot return this book.")
                
        else:
            print("Unknown command. Please type 'borrow', 'return', or 'exit'.")