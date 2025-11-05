from django.shortcuts import render
from django.http import HttpResponse

def home_page(request):
    html = """
    <h1> 1-bolim </h1>
    <a href="about/"> 2-bolim </a>
    """
    return HttpResponse(html)

def about_page(request):
    html = """
    <h1> 2-bolim </h1>
    <a href=""> 2-bolim </a> <br>
    <a href="../"> 1-bolim </a>
    """
    return HttpResponse(html)

def pages(request,page):
    html = f"""
    <h1> {page}-bolim </h1>
    <a href=""> 2-bolim </a> <br>
    <a href="../"> 1-bolim </a>
    """
    return HttpResponse(html)