from rest_framework import generics, parsers, permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from taikhoan.models import BacSi, BenhNhan, ChuyenKhoa, User
from taikhoan import serializers

class UserViewSet(viewsets.ViewSet, generics.CreateAPIView):
    """
    POST   /users/                     
    GET    /users/current-user/        
    PATCH  /users/current-user/        
    """
    queryset = User.objects.filter(is_active=True)
    serializer_class = serializers.DangKySerializer
    parser_classes = [parsers.MultiPartParser]


    @action(methods=["get", "patch"], detail=False, url_path="current-user", permission_classes=[permissions.IsAuthenticated])
    def get_current_user(self, request):
        user = request.user
        if request.method == "PATCH":
            s = serializers.TaiKhoanSerializer(user, data=request.data, partial=True)
            s.is_valid(raise_exception=True)
            s.save()

            if hasattr(user, 'benhnhan'):
                bn = serializers.BenhNhanSerializer(user.benhnhan, data=request.data, partial=True)
                bn.is_valid(raise_exception=True)
                bn.save()
            elif hasattr(user, 'bacsi'):
                bs = serializers.BacSiSerializer(user.bacsi, data=request.data, partial=True)
                bs.is_valid(raise_exception=True)
                bs.save()

        return Response(serializers.CurrentUserSerializer(user).data)  

class ChuyenKhoaViewSet(viewsets.ViewSet, generics.ListAPIView):
    """
    GET /chuyen-khoa/               
    GET /chuyen-khoa/{id}/bac-si/   
    """
    queryset = ChuyenKhoa.objects.order_by("ten")
    serializer_class = serializers.ChuyenKhoaSerializer

    @action(methods=["get"], detail=True, url_path="bac-si")
    def bac_si(self, request, pk=None):
        dsbacsi = BacSi.objects.filter(chuyenkhoa_id=pk).select_related("chuyenkhoa")
        return Response(serializers.BacSiSerializer(dsbacsi, many=True).data)

class BacSiViewSet(viewsets.ViewSet, generics.ListAPIView, generics.RetrieveAPIView):
    """
    GET /bac-si/                      
    GET /bac-si/{id}/               
    """
    serializer_class = serializers.BacSiSerializer

    def get_queryset(self):
        qs = BacSi.objects.select_related("chuyenkhoa").order_by("ho_ten")
        chuyenkhoa = self.request.query_params.get("chuyenkhoa")
        if chuyenkhoa:
            qs = qs.filter(chuyenkhoa_id=chuyenkhoa)
        kw = self.request.query_params.get("kw")
        if kw:
            qs = qs.filter(ho_ten__icontains=kw)
        return qs