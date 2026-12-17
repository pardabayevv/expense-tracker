from django import forms
from .models import Category, Account, Transaction


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'type', 'color', 'is_active']
        widgets = {
            'color': forms.TextInput(attrs={'type': 'color', 'class': 'form-control form-control-color'}),
        }

    def clean_name(self):
        name = self.cleaned_data['name']
        duplicates = Category.objects.filter(user_id=self.instance.user_id, name=name)
        if self.instance.pk:
            duplicates = duplicates.exclude(pk=self.instance.pk)
        if duplicates.exists():
            raise forms.ValidationError("Bu nomli kategoriya allaqachon mavjud.")
        return name


class AccountForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ['name', 'currency', 'initial_balance', 'is_archived']


    def clean_name(self):
        name = self.cleaned_data['name']
        duplicates = Account.objects.filter(user_id=self.instance.user_id, name=name)
        if self.instance.pk:
            duplicates = duplicates.exclude(pk=self.instance.pk)
        if duplicates.exists():
            raise forms.ValidationError("Bu nomli hamyon allaqachon mavjud.")
        return name