from django.contrib import admin
from  .models import User,Book,Borrow

# Register your models here.

admin.site.register(Book)
admin.site.register(Borrow)