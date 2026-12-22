from django.contrib.auth.forms import BaseUserCreationForm
from .models import Users

class RegisterForm(BaseUserCreationForm):
    class Meta:
        model = Users
        
        fields = [
            "first_name",
            "last_name",
            "email",
            'phone'
        ]