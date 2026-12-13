from django.db import models
from django.contrib.auth.models import User



TYPE=[
    ("income", "Income"),
    ("expense", "Expense")
]


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=5, decimal_places=2, default=0)



class Transaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=5, decimal_places=2)
    type = models.CharField(choices=TYPE, max_length=50)
    created_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title
    

