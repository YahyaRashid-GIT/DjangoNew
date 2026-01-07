from django.shortcuts import render
from .models import Employee,Product
# Create your views here.

def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def insertData(request):
    if request.method=="POST":
           name=request.POST.get('name')
           email=request.POST.get('email')
           age=request.POST.get('age')
           gender=request.POST.get('gender')
           print(name,age,email,gender)
           query=Employee(name=name,email=email,age=age,gender=gender)
           query.save()
    return render(request,'index.html')

def viewData(request):
     data=Employee.objects.all()
     context={"data":data}
     return render(request,"view.html",context)

def updateData(request,id):
    if request.method=="POST":
        name=request.POST["name"]
        email=request.POST["email"]
        age=request.POST["age"]
        gender=request.POST["gender"]
 
        query=Employee.objects.get(id=id)
        query.name=name
        query.email=email
        query.age=age
        query.gender=gender
        query.save()
        return viewData(request)
    d=Employee.objects.get(id=id)
    context={"d":d}
    return render(request,"update.html",context)

def deleteData(request,id):
    data=Employee.objects.get(id=id)
    data.delete()
    return viewData(request)

def products_page(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})