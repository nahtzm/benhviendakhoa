from django.db import models
from django.contrib.auth.models import AbstractUser
from cloudinary.models import CloudinaryField

class GioiTinh(models.TextChoices):
    NAM = "nam", "Nam"
    NU = "nu", "Nữ"
    KHAC = "khac", "Khác"

class User(AbstractUser):
    phone = models.CharField(max_length=20, blank=True)
    avatar = CloudinaryField(null=True)
    ho_ten = models.CharField("Họ và tên", max_length=100, blank=True)
    gioi_tinh = models.CharField("Giới tính",max_length=10,  choices=GioiTinh.choices, blank=True)
    ngay_sinh = models.DateField("Ngày sinh", null=True, blank=True)


class BaseModel(models.Model):
    active = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now_add=True, null=True)
    updated_date = models.DateTimeField(auto_now=True, null=True)

    class Meta:
        abstract = True

class ChuyenKhoa(BaseModel):
    ten = models.CharField("Tên chuyên khoa", max_length=100, unique=True)
    mo_ta = models.TextField("Mô tả", blank=True)


    def __str__(self):
        return self.ten

class BenhNhan(BaseModel):
    taikhoan = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="benhnhan"
    )
    dia_chi = models.CharField("Địa chỉ", max_length=255, blank=True)
    nhom_mau = models.CharField("Nhóm máu", max_length=5, blank=True)
    di_ung = models.TextField("Dị ứng", blank=True)
    so_bhyt = models.CharField("Số BHYT", max_length=30, blank=True)

    def __str__(self):
        return self.ho_ten or self.taikhoan.username

class BacSi(models.Model):
    taikhoan = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="bacsi"
    )
    chuyenkhoa = models.ForeignKey(
        ChuyenKhoa, on_delete=models.PROTECT, related_name="cac_bacsi"
    )
    so_chung_chi = models.CharField("Số chứng chỉ hành nghề", max_length=50, blank=True)
    hoc_vi = models.CharField("Học vị", max_length=100, blank=True)
    so_nam_kinh_nghiem = models.PositiveIntegerField("Số năm kinh nghiệm", default=0)
    phi_kham = models.DecimalField("Phí khám", max_digits=12, decimal_places=0, default=0)
    gioi_thieu = models.TextField("Giới thiệu", blank=True)

    def __str__(self):
        return self.ho_ten or self.taikhoan.username