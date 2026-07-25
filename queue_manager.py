from dataclasses import dataclass


@dataclass
class BookPackage:
    photo=None
    epub=None
    pdf=None
    sticker=None
    title=None
    author=None


class QueueManager:

    def __init__(self):
        self.current = BookPackage()

    def add_photo(self, file_id):
        self.current.photo = file_id

    def add_epub(self, file_id, title=None, author=None):
        self.current.epub = file_id
        self.current.title = title
        self.current.author = author

    def add_pdf(self, file_id):
        self.current.pdf = file_id

    def add_sticker(self, file_id):
        self.current.sticker = file_id

    def is_complete(self):
        return (
            self.current.photo is not None
            and self.current.epub is not None
            and self.current.pdf is not None
            and self.current.sticker is not None
        )

    def consume(self):
        book = self.current
        self.current = BookPackage()
        return book
