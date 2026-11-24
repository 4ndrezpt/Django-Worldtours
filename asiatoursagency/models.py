from django.db import models

# Create your models here.
class Tour(models.Model):
    #we need a destination, country, # nights, price for the tour
    origin_country = models.CharField(max_length=64)
    destination_country = models.CharField(max_length=64)
    number_of_nights = models.IntegerField()
    price = models.IntegerField()

    #string representation of the tours
    def __str__(self):
        return (f"ID:{self.id}, \nFrom:{self.origin_country},\nTo:{self.destination_country},\n# nights:{self.number_of_nights}\nPrice:{self.price}")
