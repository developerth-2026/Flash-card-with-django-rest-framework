from rest_framework.serializers import ModelSerializer
from api.models import Flashcard

class CreateFlashCardSerializer(ModelSerializer):
    
    class Meta:
        model = Flashcard
        fields = ("question" , "answer")
        
class UpdateFlashCardSerializer(ModelSerializer):
    
    class Meta:
        model = Flashcard
        fields = ("question" , "answer")     
        
class GetFlashCardSerializer(ModelSerializer):
              
    class Meta:
            model = Flashcard
            fields = '__all__'         