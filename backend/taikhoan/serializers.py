
from rest_framework import serializers

from taikhoan.models import BacSi, BenhNhan, ChuyenKhoa, User


class DangKySerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'username',
            'password',
        ]
        extra_kwargs = {
            'password': {
                'write_only': True,
            }
        }

    def create(self, validated_data):
        taikhoan = User(**validated_data)
        taikhoan.set_password(taikhoan.password)
        taikhoan.save()

        BenhNhan.objects.create(
            taikhoan=taikhoan,
        )
        return taikhoan


class BenhNhanSerializer(serializers.ModelSerializer):
    class Meta:
        model = BenhNhan
        exclude = ['taikhoan']


class TaiKhoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'ho_ten',
            'gioi_tinh',
            'ngay_sinh',
            'phone',
            'avatar'
        ]




class ChuyenKhoaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChuyenKhoa
        fields = '__all__'


class BacSiSerializer(serializers.ModelSerializer):
    class Meta:
        model = BacSi
        exclude = ['taikhoan']

    def to_representation(self, instance):
        data = super().to_representation(instance)

        data['ten_chuyenkhoa'] = instance.chuyenkhoa.ten

        return data
class CurrentUserSerializer(serializers.ModelSerializer):
    benhnhan = BenhNhanSerializer(read_only=True)
    bacsi = BacSiSerializer(read_only=True)

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'ho_ten',
            'gioi_tinh',
            'ngay_sinh',
            'phone',
            'avatar',
            'benhnhan',
            'bacsi'
        ]
    def to_representation(self, instance):
        data = super().to_representation(instance)

        if instance.avatar:
            data['avatar'] = instance.avatar.url

        return data