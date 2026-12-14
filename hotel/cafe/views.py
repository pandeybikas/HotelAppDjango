from django.shortcuts import render, redirect
from .forms import CafeModelForm
from .models import Cafe
from django.contrib.auth.decorators import login_required
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import CafeSerializer

#API view for Cafe
class CafeListAPIView(APIView):
    def get(self, request):
        cafes= Cafe.objects.all()
        serializer= CafeSerializer(cafes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# # Create your views here.
# def cafelist(request):
#     all_cafe = Cafe.objects.all()
#     context = {
#         'all_cafe' : all_cafe
#     }
#     return render(request, 'cafe-list.html', context)

class CafeAddToList(APIView):
    def post(self, request):
        serializer= CafeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

# # @login_required(login_url='login')
# def addCafe(request):
#     form = CafeModelForm()
#     if request.method == "POST":
#         form = CafeModelForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
    
#     context ={
#         'form' : form
#     }
#     return render(request, 'add-cafe.html', context)