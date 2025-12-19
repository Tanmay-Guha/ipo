from rest_framework import viewsets, filters
from .models import IPO
from .serializers import IPOSerializer
from django.shortcuts import render

class IPOViewSet(viewsets.ModelViewSet):
    queryset = IPO.objects.all()
    serializer_class = IPOSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['company_name', 'status']
    ordering_fields = ['open_date', 'listing_date', 'current_return']

def home_view(request):
    ipos = IPO.objects.all()
    return render(request, 'index.html', {'ipos': ipos})
