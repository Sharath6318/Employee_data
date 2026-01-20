from django.shortcuts import render
from django.views.generic import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from json import loads
from django.http import JsonResponse
from employees.models import employee

@method_decorator(csrf_exempt, name="dispatch")
class EmployeeView(View):

    def get(self,request,*args,**kwargs):

        qs = employee.objects.all()

        result = [{"id":t.id,"name":t.title,"department":t.department,"salary":t.salary,"location":t.location,"experience":t.experience,'age':t.age,"email":t.email,"phone":t.phone} for t in qs]

        return JsonResponse({"data":result,"status":"ok200"})

    def post(self,request,*args,**kwargs):
        
        data = loads(request.body)

        employee.objects.create(
            title =data.get("title"),
            department = data.get("department"),
            salary = data.get("salary"),
            location = data.get("location"),
            experience = data.get("experience"),
            age = data.get('age'),
            email = data.get("email"),
            phone = data.get("phone")
        )
        return JsonResponse({"msg":"created"})

@method_decorator(csrf_exempt, name = "dispatch")
class UpdateDeleteRetriveView(View):
    
    def get(self, register, *args, **kwargs):

        id = kwargs.get('pk')

        data = employee.objects.get(id = id)

        res = {
               'title' : data.title, 
               "department" : data.department, 
               'salary' : data.salary, 
               "location" : data.location,
               "experiene" : data.experience,
               "age" : data.age,
               "email" : data.email,
               'phone' : data.phone
            }
        
        return JsonResponse({"data" : res, "status" : "200 ok"})

    def put(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        data = loads(request.body)

        employee.objects.filter(id = id).update(**data)

        return JsonResponse({"msg" : "Updated" , "status" : "200 ok"})
    
    def delete(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        employee.objects.get(id = id).delete()

        return JsonResponse({'msg' : 'deleted', 'status' : '200 ok'})
