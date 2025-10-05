from django.db import models

# Create your models here.
# -----------ONE TO ONE-------------------------------
class aadhar(models.Model):
    a_no = models.IntegerField()
    created_by = models.CharField(max_length=50)
    created_date = models.DateField()
    class Meta:
        db_table = 'aadhar'
        verbose_name_plural = 'aadhar'
    def __str__(self):
        return str(self.a_no)
    
class Student(models.Model):
    s_id = models.IntegerField()
    name = models.CharField()
    email = models.EmailField()  
    a_no = models.OneToOneField(aadhar,on_delete=models.PROTECT,related_name='stu_info')  
    def __str__(self):
        return str(self.a_no)
    
    
   
# ---------One To Mnay--------------------------------------------------------------------------
class Author(models.Model):
    name = models.CharField(max_length=100)

    def _str_(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.PROTECT)

    def _str_(self):
        return self.title
    

 # ------------Many to Many-------------------------------------------------------------------
class fuel(models.Model):
   fuel_name = models.CharField(max_length=100,unique=True)

def __str__(self):
        return self.fuel_name

class Vechical(models.Model):
    V_name = models.CharField(max_length=100,unique=True)
    fuel_name = models.ManyToManyField(fuel,related_name='vechical')

    def __str__(self):
        return self.V_name