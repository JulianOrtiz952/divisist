from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Info personal", {"fields": ("username","full_name","document_id","career","semester")}),
        ("Permisos", {"fields": ("is_active","is_staff","is_superuser","groups","user_permissions")}),
        ("Fechas importantes", {"fields": ("last_login","date_joined")}),
    )
    add_fieldsets = ((None, {"classes": ("wide",), "fields": ("email","password1","password2")}),)
    list_display = ("id","email","username","is_staff")
    search_fields = ("email","username","full_name","document_id")
    ordering = ("id",)
