from django.shortcuts import render

# Create your views here.

def home(request):
    template_name = 'searchabledropdown_app/index.html'
    return render(request, template_name)

# views.py
from django.http import JsonResponse
from .models import Farmerregistration   # example model

def farmer_autocomplete(request):
    query = request.GET.get("q", "")
    results = []
    if query:
        farmers = Farmerregistration.objects.filter(name__icontains=query)
        results = [{"id": f.id, "text": f.name} for f in farmers]
    return JsonResponse(results, safe=False)
