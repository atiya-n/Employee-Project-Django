from django.shortcuts import render

# Create your views here.

from django.views.generic import View

from crm.models import EmployeeModel

from crm.forms import UserregisterForm

class CreateEmployeeView(View):

    def get(self,request):

        return render(request,"add_employee.html")
    
    def post(self,request):

        print (request.POST)

        EmployeeModel.objects.create(name = request.POST.get('username'),
                                     role = request.POST.get('userrole'),
                                     place = request.POST.get('userplace'),
                                     salary = request.POST.get('usersalary'))
        
        return render(request,"add_employee.html")
    

class EmployeeListView(View):

    def get(self,request):

        data = EmployeeModel.objects.all()

        return render(request,"employee_list.html",{"data":data})


class EmployeeUpdateView(View):

    # get request fetches values from the database and fills the input fields with current value

    def get(self,request,**kwargs):

        update_id = kwargs.get("pk")

        emp_data = EmployeeModel.objects.get(id = update_id)

        return render (request,"emp_update.html",{"emp_data":emp_data})
    
    # post method >> collects the updated data from request.POST and saves it to database

    def post(self,request,**kwargs):

        update_id = kwargs.get("pk")

        emp_data = EmployeeModel.objects.get(id = update_id)

        print(request.POST)

        emp_data.name = request.POST.get("username")

        emp_data.role = request.POST.get("userrole")

        emp_data.place = request.POST.get("userplace")

        emp_data.salary = request.POST.get("usersalary")

        emp_data.save()

        return render(request,"emp_update.html")


class EmployeeDeleteView(View):

    def get(self,request,**kwargs):

        delete_id = kwargs.get("pk")

        emp_data = EmployeeModel.objects.get(id = delete_id)

        emp_data.delete()

        return render(request,"employee_list.html")
    

class EmployeeretrieveView(View):

    def get(self,request,**kwargs):

        retrieve_id = kwargs.get("pk")

        emp_data = EmployeeModel.objects.get(id = retrieve_id)

        return render(request,"emp_details.html",{"emp_data" : emp_data})
    

class UserregisterView(View):

    def get(self,request):

        form = UserregisterForm()

        return render (request,"register.html",{"form":form})