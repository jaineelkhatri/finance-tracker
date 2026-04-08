from django.db import models
from django.contrib.auth.models import AbstractUser
from .managers import TransactionQuerySet

class User(AbstractUser):
    pass

class Category(models.Model):
    name= models.CharField(max_length=50, unique=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    class Meta:
        verbose_name_plural = 'Categories'
        constraints = [
            models.UniqueConstraint(fields=['user', 'name'], name='unique_user_category'),
            models.UniqueConstraint(fields=['name'], condition=models.Q(user=None), name='unique_global_category')
        ]

    def __str__(self):
        return self.name


class Transaction(models.Model):
        TRANSACTION_TYPE_CHOICES = (
            ('income','Income'),
            ('expense','Expense'),
        ) 

        user= models.ForeignKey(User, on_delete=models.CASCADE)
        category = models.ForeignKey(Category, on_delete=models.CASCADE)
        type= models.CharField(max_length=7, choices=TRANSACTION_TYPE_CHOICES)
        amount = models.DecimalField(max_digits=10, decimal_places=2)
        date = models.DateField()

        objects = TransactionQuerySet.as_manager()

        def __str__(self):
            return f"{self.type} of {self.amount} on {self.date} by {self.user}"


        class Meta:
            ordering=['-date']    
