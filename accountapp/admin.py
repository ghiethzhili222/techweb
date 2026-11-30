from django.contrib import admin

from appointmentapp.models import appointment

from .models import *
from django.contrib.auth.admin import UserAdmin

# Register your models here.
#admin.site.register(User)
@admin.register(User)
class UserAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + ("Informations", {"fields": ("first_name", "last_name", "email")}),
    pass
class appointmentStacked(admin.StackedInline):  
    model = appointment
    extra = 0

class doctorperso(admin.ModelAdmin):
    inlines = [appointmentStacked,]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)
        
admin.site.register(Doctor, doctorperso)
admin.site.register(Patient)    
admin.site.register(Speciality)