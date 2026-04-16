from rest_framework import serializers

from .models import Automobile


class AutomobileSerializer(serializers.ModelSerializer):

    class Meta:
        
        model = Automobile
        fields = ('id', 'model_name', 'year', 'price')
        read_only_fields = ('id',)
        
        

    def validate_model_name(self, value):
        
        if len(value) < 2:
            raise serializers.ValidationError(
                'Model nomi juda qisqa bolmasligi kerak'
            )
            
            
        return value



    def validate_year(self, value):
        
        if value < 1900 or value > 2026:
            raise serializers.ValidationError(
                'Yil 1900 dan katta va 2026 dan kichik bolishi kerak'
            )
            
            
        return value



    def validate_price(self, value):
        
        if value <= 0:
            raise serializers.ValidationError(
                'Narx 0 dan katta bolishi kerak'
            )
            
            
        return value
    
    
    
    
class AutomobilAdminSerializer(serializers.ModelSerializer):

    class Meta:
        
        model = Automobile
        fields = ('id', 'model_name', 'year', 'price')
        read_only_fields = ('id',)