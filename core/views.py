from django.shortcuts import render

def to_do(request):
    return  render(request,"index.html")