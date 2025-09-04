from django.shortcuts import render

# Create your views here.
def jai(resquest):
    return render(resquest,'jai.html')
def login(resquest):
    return render(resquest,'login.html')
def jspider(resquest):
    return render(resquest,'jspider.html')
def demo(resquest):
    return render(resquest,'demo.html')
def hello(resquest):
    return render(resquest,'hello.html')