import unittest
from book import Book
from book_manager import BookManager

class TestBookManager(unittest.TestCase):
    def setUp(self):
        self.book_manager = BookManager()

    def test_add_book(self):
        """Test menambahkan buku"""
        book = Book("Pemrograman", "Andi", 2020)
        self.book_manager.add_book(book)
        self.assertEqual(1, self.book_manager.get_book_count())

    def test_remove_existing_book(self):
        """Test menghapus buku yang ada"""
        book = Book("Basis Data", "Erlangga", 2021)
        self.book_manager.add_book(book)
        removed = self.book_manager.remove_book("Basis Data")
        self.assertTrue(removed)
        self.assertEqual(0, self.book_manager.get_book_count())
    
    def test_remove_non_existing_book(self):
        """Test menghapus buku yang tidak ada"""
        removed = self.book_manager.remove_book("Judul yang tidak ada")
        self.assertFalse(removed)
        self.assertEqual(0, self.book_manager.get_book_count())

    def test_find_books_by_author(self):
        """Test mencari buku berdasarkan author"""
        self.book_manager.add_book(Book("Buku 1", "Penulis A", 2020))
        self.book_manager.add_book(Book("Buku 2", "Penulis B", 2021))
        self.book_manager.add_book(Book("Buku 3", "Penulis A", 2022))

        books_by_author_a = self.book_manager.find_books_by_author("Penulis A")
        self.assertEqual(len(books_by_author_a), 2)
        self.assertEqual(books_by_author_a[0].title, "Buku 1")
        self.assertEqual(books_by_author_a[1].title, "Buku 3")

    def test_get_all_books(self):
        """Test mendapatkan semua buku"""
        self.book_manager.add_book(Book("Buku 1", "Penulis A", 2020))
        self.book_manager.add_book(Book("Buku 2", "Penulis B", 2021))
        all_books = self.book_manager.get_all_books()
        self.assertEqual(len(all_books), 2)
        self.assertEqual(all_books[0].title, "Buku 1")
        self.assertEqual(all_books[1].title, "Buku 2")

if __name__ == '__main__':
    unittest.main()