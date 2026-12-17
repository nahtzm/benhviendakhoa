
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User, ChuyenKhoa, BenhNhan, BacSi


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = [
        'id',
        'username',
        'ho_ten',
        'email',
        'phone',
        'gioi_tinh',
        'ngay_sinh',
        'is_active',
        'is_staff'
    ]

    search_fields = ['username', 'ho_ten', 'email', 'phone']

    list_filter = [
        'gioi_tinh',
        'is_active',
        'is_staff'
    ]

    fieldsets = BaseUserAdmin.fieldsets + (
        ('Thông tin cá nhân', {
            'fields': (
                'ho_ten',
                'phone',
                'avatar',
                'gioi_tinh',
                'ngay_sinh'
            )
        }),
    )


@admin.register(ChuyenKhoa)
class ChuyenKhoaAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'ten',
        'active',
        'created_date'
    ]

    search_fields = ['ten']
    list_filter = ['active']


@admin.register(BenhNhan)
class BenhNhanAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'get_ho_ten',
        'get_username',
        'get_email',
        'get_gioi_tinh',
        'get_ngay_sinh',
        'nhom_mau',
        'active'
    ]

    search_fields = [
        'taikhoan__ho_ten',
        'taikhoan__username',
        'taikhoan__email'
    ]

    list_filter = ['active', 'taikhoan__gioi_tinh']

    @admin.display(description='Họ tên')
    def get_ho_ten(self, obj):
        return obj.taikhoan.ho_ten

    @admin.display(description='Tên đăng nhập')
    def get_username(self, obj):
        return obj.taikhoan.username

    @admin.display(description='Email')
    def get_email(self, obj):
        return obj.taikhoan.email

    @admin.display(description='Giới tính')
    def get_gioi_tinh(self, obj):
        return obj.taikhoan.gioi_tinh

    @admin.display(description='Ngày sinh')
    def get_ngay_sinh(self, obj):
        return obj.taikhoan.ngay_sinh


@admin.register(BacSi)
class BacSiAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'get_ho_ten',
        'get_username',
        'chuyenkhoa',
        'so_chung_chi',
        'hoc_vi',
        'so_nam_kinh_nghiem',
        'phi_kham'
    ]

    search_fields = [
        'taikhoan__ho_ten',
        'taikhoan__username',
        'so_chung_chi'
    ]

    list_filter = ['chuyenkhoa']

    @admin.display(description='Họ tên')
    def get_ho_ten(self, obj):
        return obj.taikhoan.ho_ten

    @admin.display(description='Tên đăng nhập')
    def get_username(self, obj):
        return obj.taikhoan.username
