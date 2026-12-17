# basic library management system
class book:
    def __init__(self, book_id, title, author):
        self.book_id=book_id
        self.title=title
        self.author=author
        self.availability=True
        self.student_name=""
        self.student_id=""

    def display(self):
        print("\n book_id:", self.book_id)
        print("book title:", self.title)
        print("author:", self.author)
        if self.availability:
            print("status: available")
        else:
            print("status: borrowed")

    def borrow(self, name, sid):
        if self.availability:
            self.availability=False
            self.student_name=name
            self.student_id=sid
            print("book borrowed successfully")
        else:
            print("book is already borrowed")

    def return_book(self):
        if not self.availabilty:
            self.availabilty=True
            self.student_name=""
            self.student_id=""
            print("book returned successfully")
        else:
            print("book is already available")  

# create multiple book objects
books=[
book(101, "python basics", "john smith"),
book(102, "learning python", "david miller"),
book(103, "advanced python", "robert wilson", False)]

while True:
    print("\n====== LIBRARAY MANAGEMENT SYSTEM======")
    print("1. display all books")
    print("2. borrow book")
    print("3. return book")
    print("4. search book by id")
    print("5. display available books")
    print("6. count available and borrowed books")
    print("7. add new book")
    print("8. remove book")
    print("9. display borrowed books")
    print("10. exit")

    choice=input("\nenter your choice:")
    # display all books
    if choice=="1":
        print("\n=========library books========")
        
        for b in books:
         b.display()
         
# borrow book
    elif choice=="2":
        bid=int(input("enter book id:"))
        name=input("enter student name:") 
        sid=input("enter student id:")
        for b in books:
            if b.book_id==bid:
                b. borrow(name, sid)
                break
            else:
                print("book not found")

# return book
    elif choice=="3":
        bid=int(input("enter book id:"))
        for b in books:
            if b.book_id==bid:
                b.return_book()
                break
            else:
                print("book not found")
                
# search bok id
    elif choice=="4":
        bid=int(input("enter book id:"))
        for b in books:
            if b.book_id==bid:
                b.display()
                break
            else:
                print("book not found") 
                
# display available books
    elif choice=="5":
        for b in books:
            if b.available:
                b.display()
                
# count books
    elif choice=="6":
        available=0
        count=0
        for b in books:
            if b.available:
                available+=1
            else:
                borrowed+=1
        print("available book:", available)
        print("borrowed books", borrowed)                                               

    elif choice=="10":
        print("thankyou!")
        break

    else:
        print("invalid choice")























































































































