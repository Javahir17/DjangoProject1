from django.db import models



class Service(models.Model):
    title = models.CharField(max_length=150)
    about = models.CharField(max_length=300)

    def __str__(self):
        return self.title

class Testimonials(models.Model):
    about = models.CharField(max_length=150)
    title = models.CharField(max_length=300)
    job = models.CharField(max_length=300)
    img = models.ImageField()

    def __str__(self):
        return self.title

