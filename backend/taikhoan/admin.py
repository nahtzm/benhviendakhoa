from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class TaiKhoanAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Thông tin thêm", {"fields": ("phone", "avatar")}),)