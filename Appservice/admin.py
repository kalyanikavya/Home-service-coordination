from django.contrib import admin

# Register your models here.
from Appservice.models import Category, photo, ContactMessage, Booking, Feedback, Payment

admin.site.register(Category)
admin.site.register(photo)
admin.site.register(ContactMessage)
admin.site.register(Booking)
admin.site.register(Feedback)
admin.site.register(Payment)