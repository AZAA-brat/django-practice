from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=200, help_text="Author's full name")
    country = models.CharField(max_length=100, blank=True, help_text="Author's country (optional)")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Author"
        verbose_name_plural = "Authors"


class Book(models.Model):
    title = models.CharField(max_length=200, help_text="Book title")
    author = models.ForeignKey(
        Author, on_delete=models.CASCADE, related_name="books", help_text="Book author"
    )
    pages = models.IntegerField(help_text="Number of pages")
    published_date = models.DateField(help_text="Publication date (YYYY-MM-DD)")
    genre = models.CharField(max_length=100, blank=True, help_text="Genre (optional)")
    in_stock = models.BooleanField(default=False, help_text="Whether the book is in stock")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Book"
        verbose_name_plural = "Books"
