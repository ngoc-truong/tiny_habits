from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils import timezone

# Create your models here.


class Aspiration(models.Model):
    """An aspiration data model which represent the user's goals which s/he wants to achieve.
    """
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(
        verbose_name="Date published", default=timezone.now)
    users = models.ManyToManyField(User, related_name="aspirations")

    def __str__(self):
        return self.title


class Behavior(models.Model):
    """A behavior data model which represent behaviors.
    """
    title = models.CharField(max_length=200)
    description = models.TextField()

    # Many to many relationship
    aspirations = models.ManyToManyField(Aspiration, related_name="behaviors")
    users = models.ManyToManyField(
        User, through="UserBehavior", related_name="behaviors")

    def __str__(self):
        return self.title


class UserBehavior(models.Model):
    """A custom User Behavior data model to add more information about the difficulty of a behavior.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    behavior = models.ForeignKey(Behavior, on_delete=models.CASCADE)

    # Further attributes for the relationship
    impact = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)])
    ability = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)])
    enough_time = models.BooleanField()
    enough_money = models.BooleanField()
    physically_capable = models.BooleanField()
    enough_energy = models.BooleanField()
    fit_to_routine = models.BooleanField()
