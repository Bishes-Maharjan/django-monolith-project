from django.shortcuts import render
from django.contrib.auth import login
from django.shortcuts import redirect
from item.models import Item, Category
from .forms import SignUpForm
# Create your views here.
def index(request):
    items = Item.objects.filter(is_sold=False)[0:6]
    categories = Category.objects.all()

    return render(request, "core/index.html", {
        "categories": categories,
        "items": items,
    })

def contact(request):
    return render(request, "core/contact.html")

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("core:index")
    else:
        form = SignUpForm()
    return render(request, "core/signup.html", {"form": form})