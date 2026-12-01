from django.http import HttpResponse


def inicio(request):

    return HttpResponse("DistriPura — Sistema de tareas de bodega")

def salud(request):

    return HttpResponse("ok")