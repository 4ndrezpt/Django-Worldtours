from django.shortcuts import render, HttpResponse
from .models import Tour

def home(request):
    return render(request, "index.html")
# Create your views here.
def index(request):
    tours = Tour.objects.all()
    context = { 'tours':tours}
    return render(request, 'tours/index.html', context)
    '''
    '''
    '''
    return HttpResponse("Asia Tours Agency")
    '''
    #return render(request, 'tours/index.html')
