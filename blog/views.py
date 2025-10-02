from django.shortcuts import render
from .models import Carusel, Computer, Category, Product
from django.views.generic import CreateView,UpdateView,DeleteView
# Create your views here.
def computer(request):
    return render(request, 'computer.html',context={})
def contact(request):
    return render(request, 'contact.html',context={})
def index(request):
    category = Category.objects.all()
    product = Product.objects.all()
    cat = Category.objects.get(name = "Computers")
    prodcat = product.filter(category = cat)
    catname = cat.name
    context = {
        "prodcat":prodcat,
        "cat": category,
        "prod": product,
        "catname": catname,
    }

    return render(request, 'index.html',context=context)







def mans_clothes(request):
    return render(request, 'mans_clothes.html',context={})
def womans_clothes(request):
    return render(request, 'womans_clothes.html',context={})
def sikl(request):
    carusel = Carusel.objects.all()
    return render(request, 'sikl.html',context={"caro":carusel})
def biggest(request,id):
    carusel = Carusel.objects.get(id=id)
    return render(request, 'biggest.html',context={"object":carusel})
def category(request,id):
    category = Category.objects.all()
    product = Product.objects.all()
    cat = Category.objects.get(id = id)
    compcat = Category.objects.get(name = "Computers")

    prodcat = Product.objects.all().filter(category = compcat)
    product = Product.objects.all().filter(category = cat)


    context = {
        "prodcat":prodcat,
        "cat": category,
        "prod": product,

    }

    return render(request, 'index.html',context=context)
class ComputerCreateView(CreateView):
    model = Computer
    template_name = "crud/comp_create.html"
    fields = "__all__"
    success_url = "/"
class ComputerUpdateView(UpdateView):
    model = Computer
    template_name = "crud/comp_update.html"
    fields = "__all__"
    success_url = "/"
class ComputerDeleteView(DeleteView):
    model = Computer
    template_name = "crud/comp_delete.html"
    success_url = "/"

