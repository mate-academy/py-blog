from django.shortcuts import render


def index(request):
    context = {
        "name": "Volodymyr"
    }
    return render(request, "blog/index.html", context=context)
