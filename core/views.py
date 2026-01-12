from django.shortcuts import render
from django.contrib.auth import login, logout
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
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


@login_required
@require_POST
def logout_view(request):
    """Log the user out. This view only accepts POST requests.

    It requires the user to be authenticated, logs them out and redirects to
    the homepage (configured by `LOGOUT_REDIRECT_URL`)."""
    logout(request)
    return redirect("core:index")