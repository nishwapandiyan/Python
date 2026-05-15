class Book: 
    def __init__(self ,title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages
    
    def __str__(self):
        return f"{self.title} by {self.author}"
    
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author

    def __lt__(self, other):
        return self.num_pages < other.num_pages
    
    def __gt__(self, other):
        return self.num_pages > other.num_pages
    
    def __add__(self, other):
        return f"{self.num_pages + other.num_pages}"
    
    def __contains__(self, keyword):
        return keyword in self.title or keyword in  self.author
    
    def __getitem__(self, key):
        if key == 'title':
            return self.title
        elif key == 'author':
            return self.author
        elif key == 'num_pages':
            return self.num_pages
        else:
            return f"Key {key} not found"
book_1 = Book("Love is Your's", "S.Dearson", 265)
book_2 = Book("You are your Motivation", "Mr.Jackson", 395)
book_3 = Book("Time's Now", "J.J.Williams", 485)

print(book_1)
print(book_2)
print(book_3)

print(book_1 == book_2)
print(book_2 == book_3)
print(book_3 == book_1)

print(book_1 < book_2)

print(book_3 > book_1)

print(book_1 + book_2)
print(book_2 + book_3)
print(book_3 + book_1)

print("You" in book_2)
print("You" in book_3)
print("You" in book_1)

print(book_3['title'])
print(book_3['num_pages'])
print(book_3['author'])

print(book_1['title'])
print(book_2['title'])
print(book_3['title'])