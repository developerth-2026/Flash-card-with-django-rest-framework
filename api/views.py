from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from api.serializers import  CreateFlashCardSerializer , UpdateFlashCardSerializer , GetFlashCardSerializer
from django.shortcuts import get_object_or_404 ,get_list_or_404
from api.models import Flashcard
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from drf_spectacular.utils import extend_schema


class CreateFlashCard(APIView):

    permission_classes = (IsAuthenticated,)

    @extend_schema(
        request=CreateFlashCardSerializer,
        responses={201: CreateFlashCardSerializer},
    )
    def post(self, request):

        serializer = CreateFlashCardSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )


class UpdateFlashCard(APIView):
    
    permission_classes = (IsAuthenticated , )
    @extend_schema(

        request=UpdateFlashCardSerializer,

        responses={200: UpdateFlashCardSerializer},

    )
    def put(self , request, id):
        
        
        flash_card = get_object_or_404(Flashcard , id=id )

        serializer = UpdateFlashCardSerializer(data=request.data,instance = flash_card)
        
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response(serializer.data ,status=status.HTTP_200_OK)

class DeleteFlashCard(APIView):
    
    permission_classes = (IsAuthenticated , )
    def delete(self, request , id):
        
        flash_card = get_object_or_404(Flashcard , id=id )
        flash_card.delete()
        
        return Response(status=status.HTTP_200_OK)
    
class GetFlashCard(APIView):

    permission_classes = (IsAuthenticated,)

    def get(self, request):
        flashcards = Flashcard.objects.filter(
            user=request.user
        )

        serializer = GetFlashCardSerializer(
            flashcards,
            many=True
        )

        return Response(serializer.data, status=status.HTTP_200_OK)    
   

    
    
    
    
    