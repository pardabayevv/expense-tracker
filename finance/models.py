from django.db import models
from django.conf import settings
from django.db.models import Sum
from django.utils import timezone
from unicodedata import category


class Category(models.Model):

    class Type(models.TextChoices):
        INCOME = 'income', 'Kirim'
        EXPENSE = 'expense', 'Chiqim'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE)
    name = models.CharField(
        max_length=50
    )
    type = models.CharField(
        max_length=7,
        choices=Type.choices,
        )
    color = models.CharField(
        max_length=7,
        default='#ff5733',
        blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'categories'
        constraints = [
            models.UniqueConstraint(fields=['user', 'name'], name='unique_category_per_user'),
        ]

    def __str__(self):
        return self.name


class Account(models.Model):

    class Currency(models.TextChoices):
        UZS = 'uzs', "Sum"
        USD = 'usd', "Dollar"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    name = models.CharField(max_length=50)
    currency = models.CharField(
        choices=Currency.choices,
    )                               # 14 ta raqam ketadi nuqtadan keyin 2 ta raqam
    initial_balance = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        default=0
    )
    is_archived = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'name'], name='unique_account_per_user'),
        ]

    @property
    def balance(self):
        transactions = self.transaction_set.all()
        income_transaction = transactions.filter(category__type='income')
        income = income_transaction.aggregate(total=Sum('amount'))['total'] or 0
        expense_transaction = transactions.filter(category__type='expense')
        expense = expense_transaction.aggregate(total=Sum('amount'))['total'] or 0

        return self.initial_balance + income - expense

    def __str__(self):
        return self.name


class Transaction(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    account = models.ForeignKey(
        Account,
        on_delete=models.PROTECT
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT
    )
    amount = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        default=0
    )
    date = models.DateField(default=timezone.localdate)
    note = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date', '-id']
        indexes = [models.Index(fields=['user', 'date'])]

    def __str__(self):
        return f"{self.date} {self.category} {self.amount}"