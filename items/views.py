from django.core.paginator import Paginator
from django.shortcuts import redirect, render

from .forms import ItemForm
from .models import Item


def item_list(request):
    if request.method == "POST":
        selected_item_ids = request.POST.getlist("selected_items")
        if selected_item_ids:
            Item.objects.filter(id__in=selected_item_ids).delete()
        return redirect("item-list")

    paginator = Paginator(Item.objects.all(), 10)
    page_obj = paginator.get_page(request.GET.get("page", 1))
    context = {"page_obj": page_obj}

    if request.headers.get("HX-Request") == "true":
        return render(request, "items/_item_table.html", context)

    return render(request, "items/item_list.html", context)


def add_item(request):
    if request.method == "POST":
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("item-list")
    else:
        form = ItemForm()

    return render(request, "items/item_form.html", {"form": form})
