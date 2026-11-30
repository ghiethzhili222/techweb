from django.contrib import admin
from django.utils import timezone
from accountapp.models import Doctor, Patient
from .models import appointment
@admin.action(description="Confirm selected appointments")
def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')
    
@admin.register(appointment)
class appointementAdminPers(admin.ModelAdmin):
    title = "date du rendez-vous"
    parameter_name = "filtre"
    def lookups(self, request, model_admin):
        return [
            ("today", "Aujourd'hui"),
            ("future", "Futurs"),
            ("this_week", "Cette semaine"),
        ]
    def queryset(self, request, queryset):
        today = timezone.now().localdate()
        if self.value()=="today":
            return queryset.filter(appointment_date__date=today)
        if self.value()=="future":
            return queryset.filter(appointment_date__gt=today)
    
        if self.value()=="this_week":
            start=today - timezone.timedelta(days=today.weekday())
            end = start + timezone.timedelta(days=6) 
            return queryset.filter(appointment_date__gte=start, appointment_date__lte=end)
    actions = [confirm_appointment]
    list_display = ("id", "reason", "status", "appointment_date", "doctor", "patient")
    list_filter = ("status", "appointment_date", "doctor", "patient")
    list_editable = ("status",)
    list_per_page = 2
    ordering = ("-appointment_date",)
    fieldsets = (
        ("description", {"fields": ("reason", "status")}),
        ("date and time", {"fields": ("appointment_date", "duration_minutes")}),
        ("doctor and patient", {"fields": ("doctor", "patient")}),
        ("creation and update", {"fields": ("created_at", "updated_at")}),
        
    )
    readonly_fields = ("created_at", "updated_at")