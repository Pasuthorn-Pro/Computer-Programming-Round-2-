class Book:
    def  __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_cheched_out = False

    def check_out(self):
        if not self.is_cheched_out:
            self.is_cheched_out
            return f" '{self.title}' has been checked out."
        else:
            return f" '{self.title}' is already checked out."
        
    def return_book(self):
        if self.is_cheched_out:
            self.is_cheched_out = False
            return f" '{self.title}' has been returned."
        else:
            return f" '{self.title}' was nor checked out."
        

book1 = Book("1994", "Gorge Best", "1234567890")
book2 = Book("To kill a mocking bird", "Harper Lee", "0947511126")

print(book1.check_out())
print(book1.return_book())
print(book2.check_out())