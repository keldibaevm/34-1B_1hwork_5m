import re
from rest_framework import serializers
from apps.base.models import Settings


class SettingsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Settings
        fields = "__all__"

    def validate_key(self, value):

        if not re.match(r'^[a-z_]+$', value):
            raise serializers.ValidationError(
                "key должен содержать только латиницу и _"
            )

        return value

    def validate_title(self, value):

        if len(value) < 3:
            raise serializers.ValidationError(
                "title минимум 3 символа"
            )

        return value

    def validate_description(self, value):

        if len(value) < 10:
            raise serializers.ValidationError(
                "description минимум 10 символов"
            )

        return value