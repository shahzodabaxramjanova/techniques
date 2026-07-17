from django import forms
from .models import Brand, Category, Technique


class BrandForm(forms.ModelForm):
    class Meta:
        model = Brand
        fields = "__all__"


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = "__all__"


class TechniqueForm(forms.ModelForm):
    class Meta:
        model = Technique
        fields = "__all__"