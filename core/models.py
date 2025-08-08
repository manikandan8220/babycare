from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories/')

    def __str__(self):
        return self.name
    
# pampers
class Product(models.Model):
    title = models.CharField(max_length=200, default="Untitled Product")
    name = models.CharField(max_length=100, default="Unknown")
    mrp = models.FloatField(default=0.0)
    price = models.FloatField(default=0.0)
    category = models.IntegerField(default=0)
    description = models.TextField(default="No description")

# boys
class Boys(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    category = models.CharField(max_length=50, default='Boys')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='boys/', null=True, blank=True)

# girls,boys,soap,,,,,
class Product(models.Model):
    CATEGORY_CHOICES = [
        (1, 'Boys'),
        (2, 'Girls'),
        (3, 'Soap'),
        (4, 'Bottle'),
        (5, 'Stroller'),
    ]

    title = models.CharField(max_length=200, default="Untitled Product")
    name = models.CharField(max_length=100, default="Unknown")
    mrp = models.FloatField(default=0.0)
    price = models.FloatField(default=0.0)
    category = models.IntegerField(choices=CATEGORY_CHOICES, default=1)
    description = models.TextField(default="No description")
    image = models.ImageField(upload_to='product_images/', null=True, blank=True)

    def __str__(self):
        return self.title

    def get_category_display(self):
        return dict(self.CATEGORY_CHOICES).get(self.category, 'Unknown')
  

# Testimonial
class Testimonial(models.Model):
    customer_name = models.CharField(max_length=100)
    feedback = models.TextField()

    def __str__(self):
        return self.customer_name
# FAQ
class FAQ(models.Model):
    question = models.CharField(max_length=200)
    answer = models.TextField()

    def __str__(self):
        return self.question

# Girls
class Girls(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

#  Soap
class Soap(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

# Stroller
class Stroller(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

# Bottle
class Bottle(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

#  Offers
class Offers(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

# About
class About(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

#  Contact
class Contact(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

# Addtocard
class Addtocard(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

# Payment
class Payment(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

# success_view
class success_view(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

# Search_redirect
class Search_redirect(models.Model):
    query = models.CharField(max_length=100)
    result_url = models.URLField()

    def __str__(self):
        return self.query









