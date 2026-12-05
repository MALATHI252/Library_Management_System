from rest_framework import serializers
from .models import User
from django.contrib.auth.hashers import make_password,check_password
class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(Write_only=True)
    class Meta:
        model = User
        fields = ['username','email','password','phone_number','role']
    def validate_username(self,value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "Username already exists"
            )
        return value
    def validate_email(self,value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists")
        return value
    def create(self, validated_data):

        user = User.objects.create(
            username=validated_data['username'],
            email=validated_data['email'],
            password=make_password(validated_data['password']),
            phone_number=validated_data.get('phone_number')
            
        )

        return user
class LoginSerializer(serializers.Serializer):
    username=serializers.CharField()
    password=serializers.CharField(write_only=True)
    def validate(self,data):
        username=data.get('username')
        password=data.get('password')
        try:
            user=User.objects.get(username=username)
        except User.DoesNotExist:
            raise serializers.ValidationError(
                "Invalid username or password"
            )
        if not check_password(password,user.password):
            raise serializers.ValidationError(
                "Invalid username or password"
            )
        data['user']=user
        return data
    