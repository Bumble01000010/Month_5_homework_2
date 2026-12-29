from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal

class Category(models.Model):
    name = models.CharField(max_length=99)

    @property
    def products_count(self):
        return self.products.count()

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "categories"

class Product(models.Model):
    title = models.CharField(max_length=99)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')

    @property
    def avarage_rating(self):
        avg = self.reviews.aggregate(avg=models.Avg('stars'))['avg']
        return round(avg, 2) if avg is not None else 'No ratings yet'
 
    def __str__(self):
        return self.title

star_choices = [(i, str(i)) for i in range(1, 6)]
class Review(models.Model):
    text = models.TextField(blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    stars = models.IntegerField(choices=star_choices, null=True, blank=True) 

    def __str__(self):
        return str(f'{self.product} : {self.stars}')