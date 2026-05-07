from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def  blog1(request):
    response="<h1> This is blog 1 </h1>"
    return HttpResponse(response)

def  blog2(request):
    response="<h1> This is blog 2 </h1>"
    return HttpResponse(response)