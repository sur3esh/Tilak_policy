from django.db import models


# Policy model to store insurance plans
class Policy(models.Model):
	name = models.CharField(max_length=200)
	description = models.TextField(blank=True)
	image = models.CharField(max_length=300, blank=True)

	def __str__(self):
		return self.name

class Branch(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=6)
    latitude = models.FloatField()
    longitude = models.FloatField()
    phone = models.CharField(max_length=20)
    hours = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} - {self.city}"
