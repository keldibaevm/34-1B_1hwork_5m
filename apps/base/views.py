from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from apps.base.models import Settings
from apps.base.serializer import SettingsSerializer


class PublicSettingsList(APIView):

    def get(self, request):

        settings = Settings.objects.filter(is_public=True).order_by("key")

        serializer = SettingsSerializer(settings, many=True)

        return Response(serializer.data)


class PublicSettingsDetail(APIView):

    def get(self, request, key):

        setting = get_object_or_404(Settings, key=key, is_public=True)

        serializer = SettingsSerializer(setting)

        return Response(serializer.data)

from rest_framework.permissions import IsAuthenticated
from rest_framework import status


class AdminSettingsList(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        settings = Settings.objects.all()
        serializer = SettingsSerializer(settings, many=True)

        return Response(serializer.data)

    def post(self, request):

        serializer = SettingsSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminSettingsDetail(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        setting = get_object_or_404(Settings, pk=pk)
        serializer = SettingsSerializer(setting)

        return Response(serializer.data)

    def put(self, request, pk):

        setting = get_object_or_404(Settings, pk=pk)

        serializer = SettingsSerializer(setting, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def patch(self, request, pk):

        setting = get_object_or_404(Settings, pk=pk)

        serializer = SettingsSerializer(setting, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, pk):

        setting = get_object_or_404(Settings, pk=pk)
        setting.delete()

        return Response({"message": "deleted"})