from django.db import models

# Create your models here.

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Brand(BaseModel):
    title = models.CharField(max_length=120)

    def __str__(self):
        return self.title


class Category(BaseModel):
    title = models.CharField(max_length=120)

    def __str__(self):
        return self.title


class Technique(BaseModel):
    title = models.CharField(max_length=120)
    description = models.TextField(null=True, blank=True)
    price = models.PositiveIntegerField()
    color = models.CharField(max_length=50)
    image = models.ImageField(upload_to="", default="default.jpg")
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return f"Brand: {self.brand.title} | Category: {self.category.title} | Technique: {self.title}"