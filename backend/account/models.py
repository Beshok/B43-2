from django.db import models
from django.contrib.auth.models import AbstractBaseUser,BaseUserManager

# Create your models here.
class Users(AbstractBaseUser):
    id_users = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.CharField("Почта",unique=True, max_length=255)
    phone = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=20,default="client")
    created_at = models.DateTimeField(blank=True, null=True)

    last_login = None

    objects = BaseUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]

    is_staff = False
    
    class Meta:
        managed = False
        db_table = 'users'


class Booking(models.Model):
    id_bookings = models.AutoField(primary_key=True)
    id_users = models.IntegerField()
    id_schedule = models.IntegerField()
    status = models.CharField(max_length=20)

    class Meta:
        managed = False
        db_table = 'bookings'


class Schedule(models.Model):
    id_schedule = models.AutoField(primary_key=True)
    trainer_id = models.IntegerField()
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        managed = False
        db_table = 'schedule'
