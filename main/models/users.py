from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

class CustomUserManager(BaseUserManager):
    def create_user(self, email, employee_id, password=None, **extra_fields):
        if not email:
            raise ValueError('Email must be provided')
        if not employee_id:
            raise ValueError('Employee ID must be provided')

        email = self.normalize_email(email)
        user = self.model(email=email, employee_id=employee_id, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, employee_id, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'admin')

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, employee_id, password, **extra_fields)
    
class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = [
        ('worker', 'Worker'),
        ('support', 'Support'),
        ('finance', 'Finance'),
        ('admin', 'Admin'),
    ]

    id = models.BigAutoField(primary_key=True)
    employee_id = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=255)
    surname = models.CharField(max_length=255)
    phone = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    entity = models.ForeignKey('Entity', null=True, blank=True, on_delete=models.SET_NULL, related_name="users")

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)  # required for admin access

    created_at = models.DateTimeField(auto_now_add=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'  # login field
    password = models.CharField(max_length=128, null=True, blank=True)
    REQUIRED_FIELDS = ['employee_id', 'name', 'surname']

    def __str__(self):
        return f"{self.name} {self.surname} ({self.employee_id})"
