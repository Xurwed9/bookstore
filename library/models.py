from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Book(models.Model):
    title = models.CharField(max_length=50)
    author = models.CharField(max_length=100)
    copies = models.IntegerField()
    pages = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10,decimal_places=2)
    description = models.TextField()
    photo = models.ImageField(upload_to='books/',null=True,blank=True)
    
    def __str__(self):
        return f"{self.title}->{self.author}->{self.copies}"
    

class Borrow(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='borrows')
    book = models.ForeignKey(Book,on_delete=models.CASCADE, related_name='borrows')
    returned = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username}->{self.book.title}"