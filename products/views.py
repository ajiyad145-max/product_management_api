from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from products.models import Product
from products.serializers import ProductSerializer
from rest_framework.response import Response
from rest_framework import authentication,permissions
from accounts.permissions import IsOwner


class ProductListCreateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def get(self,request):
        qs=Product.objects.all()
        serializers_instance=ProductSerializer(qs,many=True)
        return Response(serializers_instance.data)

    def post(self,request):
        form_data=request.data
        serializers_instance=ProductSerializer(data=form_data)
        if serializers_instance.is_valid():
            serializers_instance.save(owner=request.user)
            return Response(serializers_instance.data)
        else:
            return Response(serializers_instance.errors)


class ProductRetrieveUpdateDeleteView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]

    def get(self,request,pk=None):
        qs=Product.objects.get(id=pk)
        self.check_object_permissions(request,qs)
        serializers_instance=ProductSerializer(qs)
        return Response(serializers_instance.data)

    def put(self,request,pk=None):
        form_data=request.data
        qs=Product.objects.get(id=pk)
        self.check_object_permissions(request,qs)
        serializers_instance=ProductSerializer(qs,data=form_data)
        if serializers_instance.is_valid():
            serializers_instance.save()
            return Response(serializers_instance.data)
        else:
            return Response(serializers_instance.errors)

    def delete(self,request,pk=None):
        qs=Product.objects.get(id=pk)
        qs.delete()
        self.check_object_permissions(request,qs)
        return Response({"message":"Deleted"})