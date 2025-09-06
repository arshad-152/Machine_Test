from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Client,Project

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username",]

class ClientSerializer(serializers.ModelSerializer):

    created_by = UserSerializer(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)  


    class Meta:
        model = Client
        fields = ["id","name","email","phone","created_by","created_at","updated_at"]


class ProjectSerializer(serializers.ModelSerializer):

    client = ClientSerializer(read_only=True)
    client_id = serializers.PrimaryKeyRelatedField(queryset = Client.objects.all(),source="client",write_only=True)


    users = UserSerializer(read_only=True,many=True)
    user_ids = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(),many=True,source="users",write_only=True)


    created_by = UserSerializer(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)  




    class Meta:
        model = Project
        fields = ["id","name","client","client_id","users","user_ids","created_by","created_at","updated_at"]