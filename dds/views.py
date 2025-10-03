from django.shortcuts import render, redirect
from django.utils import timezone
from datetime import datetime
from .models import Status, Type, Category, Subcategory, Record

def index(request):
    records = Record.objects.select_related(
        "status", "type", "category", "subcategory"
    ).order_by("-created_at")

    types = Type.objects.all()
    categories = Category.objects.all()
    subcategories = Subcategory.objects.all()
    statuses = Status.objects.all()

    return render(request, "dds/index.html", {
        "records": records,
        "types": types,
        "categories": categories,
        "subcategories": subcategories,
        "statuses": statuses,
    })

def record_add(request):
    statuses = Status.objects.all()
    types = Type.objects.all()
    categories = Category.objects.all()
    subcategories = Subcategory.objects.all()

    if request.method == "POST":
        created_raw = request.POST.get("created_at")
        if created_raw:
            try:
                created_at = datetime.fromisoformat(created_raw)
            except ValueError:
                created_at = timezone.now()
        else:
            created_at = timezone.now()

        Record.objects.create(
            created_at=created_at,
            status_id=int(request.POST["status"]),
            type_id=int(request.POST["type"]),
            category_id=int(request.POST["category"]),
            subcategory_id=int(request.POST["subcategory"]),
            amount=request.POST.get("amount") or 0,
            comment=request.POST.get("comment", "")
        )
        return redirect("dds:index")

    return render(request, "dds/record_form.html", {
        "statuses": statuses,
        "types": types,
        "categories": categories,
        "subcategories": subcategories,
    })


def directories(request):
    context = {
        "statuses": Status.objects.all(),
        "types": Type.objects.all(),
        "categories": Category.objects.select_related("type").all(),
        "subcategories": Subcategory.objects.select_related("category").all(),
    }
    return render(request, "dds/directories.html", context)
