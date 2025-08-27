from django.contrib.auth.base_user import BaseUserManager
from datetime import date
#controls login, admin priviledges etc
class UserManager(BaseUserManager):
    def create_user(self, email, password = None, **extra_fields):
        
        if not email:
            raise ValueError("Email should be valid")
        #going to check if user is 18+ as that is the minimum age to invest in uk
        birthDate = extra_fields.pop('dateofbirth',None)
        #pop retrieves a value from dictionary

        if not birthDate:
            raise ValueError("Date of Birth must be provided")
        today = date.today()
        #birthDate = extra_fields['dateofbirth']
        age = today.year - birthDate.year - ((today.month, today.day) < (birthDate.month, birthDate.day))
        if age < 18:
            raise ValueError("Users must be 18 or over")


        # makes it so that ExampleUser@gmail.com = exampleuser@gmail.com
        email = self.normalize_email(email)

        # **extra_fields makes a dictionary of the other additional values
        user =self.model(email = email, **extra_fields)
        user.set_password(password)
        user.save(using = self.db)

        return user
    
    def create_superuser(self, email, password = None, **extra_fields):
        extra_fields.setdefault('is_staff',True)
        extra_fields.setdefault('is_superuser',True)
        extra_fields.setdefault('is_active',True)
        return self.create_user(email, password, **extra_fields)


