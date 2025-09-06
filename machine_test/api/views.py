from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Client,Project
from  .serailizers import ClientSerializer,ProjectSerializer

# Create your views here.

#-------------Client------------

class Client_ListView(APIView):
    
    def get(self,request):
        clients = Client.objects.all()
        serializer = ClientSerializer(clients,many=True)
        return Response(serializer.data)
    

    def post(self,request):
        serializer = ClientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user if request.user.is_authenticated else None)
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        

class Client_DetailView(APIView):
    
    def get(self,request,pk):

        client = get_object_or_404(Client,pk=pk)
        serializer = ClientSerializer(client)
        return Response(serializer.data)
    
    def put(self,request,pk):

        client = get_object_or_404(Client,pk=pk)
        serializer = ClientSerializer(client,data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=client.created_by)
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        

    def delete(self,request,pk):

        client = get_object_or_404(Client,pk=pk)
        client.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

#-----------Project-----------------

class Project_ListView(APIView):

    def get(self,request):

        projects = Project.objects.all()
        serializer = ProjectSerializer(projects,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    

    def post(self,request):

        serializer = ProjectSerializer(data=request.data)
        if serializer.is_valid():
            project = serializer.save(created_by=request.user if request.user.is_authenticated else None)
            return Response(ProjectSerializer(project).data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
class Project_DetailView(APIView):

    def get(self,request,pk):
        
        project = get_object_or_404(Project,pk=pk)
        serializer = ProjectSerializer(project)
        return Response(serializer.data)
    
    def put(self,request,pk):
        
        project = get_object_or_404(Project,pk=pk)
        serializer = ProjectSerializer(project,data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=project.created_by)
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,pk):
        project = get_object_or_404(Project,pk=pk)
        project.delete()
        return Response(status=status.HTTP_404_NOT_FOUND)

