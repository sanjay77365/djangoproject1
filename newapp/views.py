from django.shortcuts import render,HttpResponse,redirect
from. models import Teacher,User,Students
from django.contrib.auth import authenticate,logout,login

# Create your views here.
def home(request):
    return render(request,"home.html")

def studregister(request):
    if request.method=="POST":
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        email=request.POST['email']
        address=request.POST['address']
        phone_number=request.POST['phone_number']
        guardian=request.POST['guardian']
        username=request.POST['username']
        password=request.POST['password']
        x=User.objects.create_user(first_name=first_name,last_name=last_name,email=email,
                                  address=address,phone_number=phone_number,
                                  username=username,password=password,usertype='student',is_active=False)
        x.save()
        y=Students.objects.create(student_id=x,guardian=guardian)
        y.save()
        return HttpResponse("saved")
    else:
        return render(request,"register.html")
    
  

    

def teacherregister(request):
    if request.method=="POST":
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        email=request.POST['email']
        address=request.POST['address']
        phone_number=request.POST['phone_number']
        salary=request.POST['salary']
        experience=request.POST['experience']
        username=request.POST['username']
        password=request.POST['password']
        x=User.objects.create_user(first_name=first_name,last_name=last_name,email=email,
                                  address=address,phone_number=phone_number,
                                  username=username,password=password,usertype='teacher',is_staff=True,is_active=True)
        x.save()
        y=Teacher.objects.create(teacher_id=x,salary=salary,experience=experience)
        y.save()
        return HttpResponse("saved")
        
    else:
        return render(request,"registerrr.html")
    

def admins(request):
    return render(request,"admin.html")

def logins(request):
    if request.method=="POST":
        username=request.POST["username"]
        password=request.POST["password"]
        userpass=authenticate(request,username=username,password=password)
        if userpass is not None and userpass.is_superuser==1:
            return redirect("admins")
        elif userpass is not None and userpass.is_staff==1:
            login(request,userpass)
            request.session['teacher_id']=userpass.id
            return redirect("teacherhome")
        elif userpass is not None and userpass.is_active==1:
            login(request,userpass)
            request.session["student_id"]=userpass.id
            return redirect("studenthome")
        else:
            return HttpResponse("invalid login")
    else:
        return render(request,"login.html")
    

def view_student_admin(request):
    view=Students.objects.select_related('student_id').all()
    return render(request,'adminviewstudent.html',{"data":view})  

def approvestud(request,id):
    stud=Students.objects.select_related("student_id").get(id=id)
    stud.student_id.is_active=True
    stud.student_id.save()
    return redirect("viewstudent")

def teacherhome(request):
    return render(request,"teacher.html")


def studenthome(request):
    return render(request,"student.html")




def approvestud(request,id):
    stud=Students.objects.select_related('student_id').get(id=id)
    stud.student_id.is_active=True
    stud.student_id.save()
    return redirect('view_student_admin')


def deletestudent(request,id):
    stud=Students.objects.select_related('student_id').get(id=id)
    stud.student_id.delete()
    return redirect('view_student_admin')

def editstudentprofile(request):
    stud=request.session.get('student_id')
    student=Students.objects.get(student_id_id=stud)
    user=User.objects.get(id=stud)
    return render(request,'updatestudent.html',{'view':student,'data':user})


def updatestudent(request,id):
    if request.method=='POST':
        stud=Students.objects.get(id=id)
        uid=stud.student_id_id
        user=User.objects.get(id=uid)
        user.first_name=request.POST["first_name"]
        user.last_name=request.POST["last_name"]
        user.email=request.POST["email"]
        user.address=request.POST["address"]
        user.phone_number=request.POST["phone_number"]
        user.save()
        stud.guardian=request.POST["guardian"]
        stud.save()
        return redirect(view_student_admin)
    



def view_teacher_admin(request):
    view=Teacher.objects.select_related('teacher_id').all()
    return render(request,'adminviewteacher.html',{"data":view})    
    
def editteacherprofile(request):
    teach=request.session.get('teacher_id')
    teacher=Teacher.objects.get(teacher_id_id=teach)
    user=User.objects.get(id=teach)
    return render(request,'updateteacher.html',{'view':teacher,'data':user})


def updateacher(request,id):
    if request.method=='POST':
        teach=Teacher.objects.get(id=id)
        uid=teach.teacher_id_id
        user=User.objects.get(id=uid)
        user.first_name=request.POST["first_name"]
        user.last_name=request.POST["last_name"]
        user.email=request.POST["email"]
        user.address=request.POST["address"]
        user.phone_number=request.POST["phone_number"]
        user.save()
        teach.salary=request.POST["salary"]
        teach.experience=request.POST["experience"]
        teach.save()
        return redirect(view_teacher_admin)
       
       
def logouts(request):
    if "student_id" in request.session:
        del request.session['student_id']
    else:
        if "teacher_id" in request.session:
          del request.session['teacher_id']
    logout(request)
    return redirect("home")


def templates(request):
    return render(request,"index.html")