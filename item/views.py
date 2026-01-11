from django.shortcuts import render, get_object_or_404
from .models import Item, Category
from django.contrib.auth.decorators import login_required
from .forms import NewItemForm
from django.shortcuts import redirect

def items(request):
    items = Item.objects.filter(is_sold=False)
    categories = Category.objects.all()
    return render(request, "item/items.html", {
        "items": items,
        "categories": categories,
    })


def detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    related_item = Item.objects.filter(category=item.category, is_sold=False).exclude(pk=pk)[0:3]
    return render(request, "item/detail.html", {"item": item, "related_items": related_item})

@login_required
def new(request):
    if request.method == "POST":    
        form = NewItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save()
            item.save()

            return redirect("item:detail", pk=item.id)
    else:
        form = NewItemForm()

    return render(request, "item/form.html", {"form": form})

def edit(request, pk):
    item = get_object_or_404(Item, pk=pk)
    return render(request, "item/detail.html", {"item": item})

def delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    return render(request, "item/detail.html", {"item": item})