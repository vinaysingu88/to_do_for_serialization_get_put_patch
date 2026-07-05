import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from .models import user
from django.views.decorators.csrf import csrf_exempt

from .serializers import usersserializer
# Create your views here.
def mainpage(req):
    return HttpResponse('HELLO There....!')

def get_user(req,int_id):
    s=user.objects.get(id=int_id)
    print(s.name)
    return JsonResponse(usersserializer(s).data)
@csrf_exempt
def post_user(req):
    s=req.body
    data=json.loads(s)
    serial=usersserializer(data=data)
    if serial.is_valid():
        serial.save()
        return JsonResponse({'status':'correct baby'})
    return JsonResponse({'status':'try again baby'})

@csrf_exempt
def put_patch(req,int_id):
    s=user.objects.get(id=int_id)
    m=json.loads(req.body)
    n=usersserializer(s,data=m,partial=True)
    if n.is_valid():
        n.save()
        return JsonResponse(n.data)
    return JsonResponse(n.errors)


def getall(req):
    s=user.objects.all()
    u=usersserializer(s,many=True)
    return JsonResponse({'users':u.data})
