from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Topic, Video

# Register the custom user model
admin.site.register(CustomUser, UserAdmin)

# Register Topic and Video models
admin.site.register(Topic)
admin.site.register(Video)