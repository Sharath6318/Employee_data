from django.db import models

class employee(models.Model):

    title = models.CharField(max_length=200)
    department = models.CharField(max_length=200)
    salary = models.PositiveIntegerField()
    location = models.CharField(max_length=200)
    experience = models.PositiveIntegerField()
    age = models.PositiveIntegerField()
    email = models.EmailField(max_length=254)
    phone = models.PositiveBigIntegerField()


    def __str__(self):
        return self.title