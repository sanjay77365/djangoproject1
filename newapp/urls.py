from django.urls import path
from newapp import views

urlpatterns=[
    path('',views.home,name='home'),
    path('studregister',views.studregister,name='studregister'),
    path('teacherregister',views.teacherregister,name='teacherregister'),
    path('admins',views.admins,name='admins'),
    path('login',views.logins,name='login'),
    path('view_student_admin',views.view_student_admin,name='view_student_admin'),
    path('approvestud',views.approvestud,name='approvestud'),
    path('teacherhome',views.teacherhome,name='teacherhome'),
    path('studenthome',views.studenthome,name='studenthome'),
    path('approvestud/<int:id>',views.approvestud,name='approvestud'),
    path('deletestudent/<int:id>',views.deletestudent,name='deletestudent'),
    path('editstudentprofile',views.editstudentprofile,name='editstudentprofile'),
    path('updatestudent/<int:id>',views.updatestudent,name='updatestudent'),
    path('editteacherprofile',views.editteacherprofile,name='editteacherprofile'),
    path('updateacher/<int:id>',views.updateacher,name='updateacher'),
    path('view_teacher_admin',views.view_teacher_admin,name='view_teacher_admin'),
    path('logouts',views.logouts,name='logouts'),
    path('templates',views.templates,name='templates'),

    

]