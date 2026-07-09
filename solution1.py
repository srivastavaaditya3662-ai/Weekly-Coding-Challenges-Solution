class BorrowLimitExceeded(Exception):
    pass


class Member:
    def __init__(self, member_id, name, membership_type):
        self.member_id = member_id
        self.name = name
        self.membership_type = membership_type
        self.__borrowed_books = 0

    def get_borrowed_books(self):
        return self.__borrowed_books

    def set_borrowed_books(self, books):
        self.__borrowed_books = books

    def borrow_book(self, books):
        pass

    def return_book(self, books):
        if 0 <= books <= self.__borrowed_books:
            self.__borrowed_books -= books

    def display_details(self):
        print("Member ID        :", self.member_id)
        print("Name             :", self.name)
        print("Membership Type  :", self.membership_type)
        print("Books Borrowed   :", self.__borrowed_books)
        print("Remaining Limit  :", self.max_limit - self.__borrowed_books)


class RegularMember(Member):
    max_limit = 3

    def __init__(self, member_id, name):
        super().__init__(member_id, name, "Regular")

    def borrow_book(self, books):
        if self.get_borrowed_books() + books > self.max_limit:
            raise BorrowLimitExceeded(
                "Regular Member can borrow a maximum of 3 books."
            )
        self.set_borrowed_books(self.get_borrowed_books() + books)


class PremiumMember(Member):
    max_limit = 10

    def __init__(self, member_id, name):
        super().__init__(member_id, name, "Premium")

    def borrow_book(self, books):
        if self.get_borrowed_books() + books > self.max_limit:
            raise BorrowLimitExceeded(
                "Premium Member can borrow a maximum of 10 books."
            )
        self.set_borrowed_books(self.get_borrowed_books() + books)


members = []

n = int(input("Enter number of members: "))

for i in range(n):
    print(f"\nMember {i + 1}")
    member_id = input("Member ID: ")
    name = input("Name: ")
    mtype = input("Membership Type (Regular/Premium): ")

    if mtype == "Regular":
        member = RegularMember(member_id, name)
    else:
        member = PremiumMember(member_id, name)

    borrow = int(input("Books to Borrow: "))

    try:
        member.borrow_book(borrow)

        if mtype == "Premium":
            ret = int(input("Books to Return: "))
            member.return_book(ret)

        members.append(member)

    except BorrowLimitExceeded as e:
        members.append(e)

print("\n----------- MEMBER DETAILS -----------\n")

for item in members:
    if isinstance(item, Member):
        item.display_details()
    else:
        print("BorrowLimitExceeded:", item)

    print("\n--------------------------------------")