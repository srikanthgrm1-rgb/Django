from django.shortcuts import render, redirect

# Create your views here.
def std_dashboard(req):
    return render (req,"Student/Dashboard.html")

def std_profile(req):
    return render(req,"Student/profile.html")

def course_details(req):
    return render(req,"Student/course_details.html")

def std_login(req):
    if req.method=='POST':
        return redirect('std_dashboard')
    return render(req,"Student/std_login.html")

def std_logout(req):
    return redirect('std_login')



# ADMIN views

def add_student(req):
    if req.session.get('admin_session')!=None:

        return render(req,"Admin/add_student.html")
    else:
        return redirect('admin_login')

def course_allocation(req):
    return render(req,'Admin/course_allocation.html')

def video_allocation(req):
    return render(req,'Admin/videos_allocation.html')

def std_details(req):
    return render(req,'Admin/Student_details.html')

def admin_login(req):
    if req.method=='POST':
        user=req.POST.get('Username')
        password=req.POST.get('password')
        if user=='ADMIN' and password=='ADMIN':
            req.session['admin_session']='ADMIN'
        return redirect('add_student')
    return render(req,'Admin/admin_login.html')

def admin_logout(req):
    return redirect('admin_login')


    
