from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404, redirect

from .models import Url, Visit
from .serializers import UrlSerializer


class UrlApiView(APIView):

    def get(self, request):
        urls = Url.objects.all()
        serializer = UrlSerializer(urls, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        serializer = UrlSerializer(data = request.data)
        print(request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VisitApiView(APIView):

    def get(self, request, shortId):
        
        url =get_object_or_404(Url,shortId=shortId)

        Visit.objects.create(short_url=url)

        return redirect(url.redirectURL)
