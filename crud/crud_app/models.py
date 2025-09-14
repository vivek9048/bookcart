from django.contrib.auth.models import User
from django.db import models

# Create your models here.


class Author(models.Model):
    name=models.CharField(max_length=100,null=True)

    def __str__(self):
        return '{}'.format(self.name)


class Book(models.Model):
    title = models.CharField(max_length=100)
    price=models.IntegerField()
    image=models.ImageField(upload_to='book_media')
    quantity=models.IntegerField()


    author=models.ForeignKey(Author,on_delete=models.CASCADE,null=True,blank=True)


    def __str__(self):
        return '{}'.format(self.title)




