from rest_framework import serializers
from .models import Teacher,Student,Profile
from django.contrib.auth.models import User

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class RegisterSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(max_length=20,write_only=True)
    first_name = serializers.CharField(required=True)
    
    class Meta:
        model = User
        fields = ['username','password','phone','first_name','last_name']
        extra_kwargs = {'password': {'write_only': True}}
    
    def create(self, validated_data):
        print(validated_data)
        phone = validated_data.pop('phone')
        print(validated_data)
        first_name = validated_data.pop('first_name')
        
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            first_name=first_name
        )
        Profile.objects.create(user=user, phone=phone)
        return user

class LoginSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=20,write_only=True, required=True)
    password = serializers.CharField(write_only=True, required=True)