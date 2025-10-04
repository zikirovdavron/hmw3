from rest_framework import serializers
from .models import *


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['username', 'password']

    def create(self, validated_data):
        return CustomUser.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"]
        )
    


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ["id", "username"]



class CourseSerializer(serializers.ModelSerializer):

    students = UserSerializer(read_only = True,many = True)
    class Meta:
        model = Course
        fields = ['id','title','description','students']


