from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User, EWasteRequest, Notification


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password2', 'phone', 'address', 'role')
        extra_kwargs = {
            'phone': {'required': False},
            'address': {'required': False},
            'role': {'required': False},
        }
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'role', 'phone', 'address')
        read_only_fields = ('id', 'role')


class EWasteRequestSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = EWasteRequest
        fields = '__all__'
        read_only_fields = ('user', 'created_at', 'updated_at')


class EWasteRequestCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = EWasteRequest
        fields = ('device_type', 'brand', 'model', 'condition', 'quantity', 'image', 'remarks')


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'
        read_only_fields = ('user', 'created_at')



