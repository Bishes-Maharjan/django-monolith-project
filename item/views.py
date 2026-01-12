from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Item, Category
from django.contrib.auth.decorators import login_required
from .forms import EditItemForm, NewItemForm
from django.shortcuts import redirect

def items(request):

    query = request.GET.get("query", "")
    category_id = request.GET.get("category", 0)

    items = Item.objects.filter(is_sold=False)
    categories = Category.objects.all()

    if query:
        items = items.filter(Q(name__icontains=query, is_sold=False) | Q(description__icontains=query, is_sold=False))
    if category_id:
        items = items.filter(category=category_id)

    return render(request, "item/items.html", {
        "items": items,
        "categories": categories,
        "query": query,
        "category_id": int(category_id)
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
            item = form.save(commit=False)
            item.created_by = request.user
            item.save()

            return redirect("item:detail", pk=item.id)
    else:
        form = NewItemForm()

    return render(request, "item/form.html", {"form": form, 'title': 'New Item'})

@login_required
def edit(request, pk):
    item = get_object_or_404(Item, pk=pk, created_by=request.user)
    if request.method == "POST":    
        form = EditItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            item.save()

            return redirect("item:detail", pk=item.id)
    else:
        form = EditItemForm(instance=item)

    return render(request, "item/form.html", {"form": form, 'title': 'Edit Item'})

@login_required
def delete(request, pk):
    item = get_object_or_404(Item, id=pk, created_by=request.user)
    item.delete()
    items = Item.objects.filter(created_by=request.user)
    return render(request, "dashboard/index.html", {"items": items})