from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length = 200)
    author = models.CharField(max_length = 100)
    isbn = models.PositiveIntegerField()
    pusblised_year = models.DateField()
    rating = models.FloatField(blank=True,null=True)
    description = models.TextField()
    genre = models.CharField(max_length=100)




