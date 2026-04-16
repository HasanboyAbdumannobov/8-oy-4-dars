from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework.exceptions import NotFound
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .models import Automobile
from .serializers import AutomobileSerializer, AutomobilAdminSerializer



class AutomobileListCreateView(ListCreateAPIView):
    # queryset = Automobile.objects.all()
    serializer_class = AutomobileSerializer
    
    def get_queryset(self):
        return Automobile.objects.all()
    
    
    def get_serializer_class(self):
        if self.request.user.is_staff:
            return AutomobilAdminSerializer
        else:
            return AutomobileSerializer
        
        
        

class AutomobileDetailUpdateDeleteAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Automobile.objects.all()
    serializer_class = AutomobileSerializer
    lookup_url_kwarg = 'automobile_id'


    def get_object(self):
        automobile = self.queryset.get(pk=self.kwargs['automobile_id'])
        return automobile





# class AutomobileDetailView(RetrieveAPIView):
#     queryset = Automobile.objects.all()
#     serializer_class = AutomobileSerializer


# class AutomobileCreateView(CreateAPIView):
#     queryset = Automobile.objects.all()
#     serializer_class = AutomobileSerializer




# class AutomobileView(APIView):

#     def get(self, request, pk=None):
#         if pk:
#             automobile = Automobile.objects.get(pk=pk)
#             serializer = AutomobileSerializer(automobile)
#             return Response(serializer.data)

#         automobiles = Automobile.objects.all()
#         serializer = AutomobileSerializer(automobiles, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = AutomobileSerializer(data=request.data)

#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)

#         return Response(serializer.errors)

#     def put(self, request, pk):
#         automobile = Automobile.objects.get(pk=pk)
#         serializer = AutomobileSerializer(automobile, data=request.data)

#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)

#         return Response(serializer.errors)

#     def patch(self, request, pk):
#         automobile = Automobile.objects.get(pk=pk)
#         serializer = AutomobileSerializer(automobile, data=request.data, partial=True)

#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)

#         return Response(serializer.errors)
    
    

# from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
# from rest_framework import permissions
# from .serializers import AutomobileSerializer
# from .models import Automobile

# class AutoListCreateView(ListCreateAPIView):
#     queryset = Automobile.objects.all()
#     serializer_class = AutomobileSerializer
#     permission_classes = [permissions.IsAuthenticated]
    
    
# class AutoUpdateDestroyView(RetrieveUpdateDestroyAPIView):
#     queryset = Automobile.objects.all()
#     serializer_class = AutomobileSerializer
#     permission_classes = [permissions.IsAuthenticated]

