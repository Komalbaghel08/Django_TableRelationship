from django.shortcuts import render
from app.models import *

# Create your views here.

# ------------FORWARD AXIX-----------------------------------------
# def fa(req):
#     stu_data = Student.objects.get(id=1)
#     print(stu_data.name)
#     print(stu_data.email)
#     print(stu_data.a_no)
#     print(stu_data.a_no.a_no)
#     print(stu_data.a_no.created_by)
#     print(stu_data.a_no.created_date)

# ----------------Reverse axis-----------------------------------------
def ra(req):
    a_data = aadhar.objects.get(id=1)
    print(a_data.a_no)
    print(a_data.created_by)
    print(a_data.created_date)
    print(a_data.stu_info)
    print(a_data.stu_info.name)
    print(a_data.stu_info.email)
    print(a_data.stu_info.s_id)
    
def bookfa(req):
    b = Book.objects.get
    