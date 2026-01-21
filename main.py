class Author:

    # name, list of books

    def __init__(self, name):
        self.name = name
        self.books = [] # start with no books

        # sets - doesn't keep things in order
        # prevents duplicates
        # A lot of list operations can be used with sets too
        #   -- in, not in; loops ; len
        # but there are list operations sets don't have
        #   -- sorting
        # Sets have more features than lists
        #   e.g. If I have two sets, easily figure out common items


    def publish(self, book_name):
        # add the book_name to the list of books
        if book_name not in self.books:
            self.books.append(book_name)
        else:
            print('Book already exists')

def main():
    b = Author('bob')
    a = Author('alice')
    print(a.name)
    print(b.name)

    a.publish('First Book')
    a.publish('Second Book')
    a.publish('Second Book') # same name
    a.publish('Third Book')
    a.publish('Fourth Book')

    b.publish('First Book')

    print(a.books)
    print(b.books)

main()