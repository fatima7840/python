class book:
    def __init__(self, title, author,availability=True):
        self.title=title
        self.author=author
        self.availability=availability

    def display(self):
        print("book title:", self.title)
        print("author:", self.author)
        if self.availability:
            print("status: available")
        else:
            print("status: borrowed")

    def borrow(self):
        if self.availability:
            self.availability=False
            print("book borrowed successfully")
        else:
            print("book is already borrowed")

    def return_book(self):
        if not self.availabilty:
            self.availabilty=True
            print("book returned successfully")
        else:
            print("book is already available")  

# create multiple book objects
b1=book("python basics", "john smith")
b2=book("learning python", "david miller")
b3=book("advanced python", "robert wilson", False)

books=[b1, b2, b3]

while True:
    print("\n====== LIBRARAY MANAGEMENT SYSTEM======")
    print("1. display all books")
    print("2. borrow book")
    print("3. return book")
    print("4. exit")

    choice=input("enter your choice:")
    if choice=="1":
     for b in books:
         b.display()
         print()

    elif choice=="2":
        name=input("enter book title:") 
        for b in books:
            if b.title==name:
                b. borrow()
                break
            else:
                print("book not found")

    elif choice=="3":
        name=input("enter boom title:")
        for b in books:
            if b.title==name:
                b.return_book()
                break
            else:
                print("book not found")

    elif choice=="4":
        print("thankyou!")
        break

    else:
        print("invalid choice")



