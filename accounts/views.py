from django.shortcuts import render,redirect
from .forms import signup_form,jobseeker_form,jobpost_form,updateform,applyjob_form,updatejobform,updatedcompany
from django.contrib.auth import authenticate,login as auth_login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import job,JobSeekerProfile,JobApplication
from django.shortcuts import get_object_or_404
from companies.models import companies
from companies.forms import companyform
from django.contrib.auth import logout
from django.core.exceptions import ObjectDoesNotExist
from django.core.mail import send_mail

# Create your views here.

def index(request):
    return render(request,"index.html")

def signup(request):
    if request.method == "POST":
        user = signup_form(request.POST)
        if user.is_valid():
            print("Record Saved!")
            user.save()
            #Welcome Email....
            sub = "Welcome!"
            msg = """Hello,\nWelcome to HireSphere!\nYour account has been successfully created.\nNow you can explore job opportunities,\napply for jobs and manage your applications.\nWe are happy to have you with us!\nBest Regards,\nTeam HireSphere"""
            from_mail = "ptestmail22@gmail.com"
            to_mail = [request.POST["email"]]
            send_mail(subject=sub,message=msg,from_email=from_mail,recipient_list=to_mail)
            print("Mail Send it!")
            return redirect("login")
        else:
            print("Somathing Went Wrong: ",user.errors)

    else:
        user = signup_form()
    return render(request,"signup.html",{"form":user})

@login_required(login_url="login")
def jobseeker_profile(request):
    if request.user.role != "job_seeker":
        return redirect("/")
    if request.method == "POST":
        seeker = jobseeker_form(request.POST,request.FILES)
        if seeker.is_valid():
            print("Profile Record Saved!")
            profile=seeker.save(commit=False)
            profile.user = request.user 
            profile.save()
            return redirect("/")
        else:
            print(seeker.errors)
    else:
        seeker = jobseeker_form()

    return render(request, 'jobseeker_profile.html', {'form': seeker})

@login_required(login_url="login")
def jobseeker_dashboard(request):

    if request.user.role != "job_seeker":
        return redirect("login")

    return render(request,"jobseeker_dash.html")

def login(request):
    if request.method == "POST":
        unm = request.POST.get("username")
        pas = request.POST.get("password")

        vuser = authenticate(request,username=unm,password=pas)

        if vuser is not None:
            auth_login(request,vuser)
            print("Login Seccessfull!") 

            if vuser.role == "job_seeker":
                
                return redirect("jobseeker_dash")
            
            elif vuser.role == "recruiter":
                return redirect("recruiter_dash")
        else:
            messages.error(request,"Invalid Username and Password")
    return render(request,"login.html")

@login_required(login_url="login")
def browse_job(request):
    all_job = job.objects.all()

    return render(request,"browse_jobs.html",{"all_jobs":all_job})

@login_required(login_url="login")
def jobpost(request):
    if request.method == "POST":
        fm = jobpost_form(request.POST)

        if fm.is_valid():
            obj = fm.save(commit=False)

            obj.company = request.user.company

            obj.save()
            return redirect("recruiter_dash")

    else:
        fm = jobpost_form()
        print(fm.errors)
    return render(request,"jobpost.html",{"fm":fm})

@login_required(login_url="login")
def recruiter_dashboard(request):
    try:
        company = request.user.company
    except ObjectDoesNotExist:
        company = None
    if company:
        posted_jobs = job.objects.filter(company=company)
    else:
        posted_jobs = job.objects.none()
    return render(request, "recruiter.html",{"posted_jobs":posted_jobs})

@login_required(login_url="login")
def myprofile(request):
    if request.user.role != "job_seeker":
        return redirect("/")

    try:
        profile = request.user.jobseeker_profile
    except JobSeekerProfile.DoesNotExist:
        return redirect("jobseeker")

    return render(request,"myprofile.html",{"profile":profile})

@login_required(login_url="login")
def updateprofile(request):
    profile = request.user.jobseeker_profile

    if request.method == "POST":
        user = updateform(request.POST,request.FILES,instance=profile)
        if user.is_valid():
            user.save()
            request.user.email = request.POST.get("email")
            request.user.save()
            print("Profile Updated")
            return redirect("myprofile")
        else:
            print(user.errors)

    else:
        user = updateform(instance=profile)
    return render(request,"updateprofile.html",{"form":user})

@login_required(login_url="login")
def apply_job(request, job_id):
    print("APPLY JOB VIEW CALLED!")
    if request.user.role != "job_seeker":
        return redirect("/")

    profile = request.user.jobseeker_profile

    selected_job = get_object_or_404(job, id=job_id)

    if JobApplication.objects.filter(
        applicant=profile,
        job=selected_job
    ).exists():
        return redirect("/login")

    if request.method == "POST":

        fm = applyjob_form(request.POST)

        if fm.is_valid():

            application = fm.save(commit=False)

            application.applicant = profile
            application.job = selected_job

            application.save()
            #Submitted Email....
            sub = "Application Confirmation!"
            msg = """Hello,\nYour job application has been successfully submitted!\nThank you for applying through HireSphere.\nYour application is now under review.\nYou will receive another email when the recruiter updates your application status.\nBest Regards,\nTeam HireSphere"""
            from_mail = "ptestmail22@gmail.com"
            to_mail = [request.user.email]
            print("This Email: ",to_mail)
            send_mail(subject=sub,message=msg,from_email=from_mail,recipient_list=to_mail)
            print("Email Send it!")
            #Application Accept send Admin Email....
            name = application.applicant.name
            mail = application.applicant.user.email
            experience = application.applicant.experience
            qualification = application.applicant.qualification
            skills = application.applicant.skills
            subadmin = "New Application Accepted – Candidate Details | HireSphere"
            msg2admin = f"""Dear Recruiter,\nYou have successfully accepted a job application on HireSphere.\nCandidate Details:\nCandidate Name: {name}\nEmail: {mail}\nExperience: {experience}\nQualification: {qualification}\nSkills: {skills}\nApplication Status: Accepted\nPlease log in to your HireSphere recruiter dashboard to view the candidate's complete profile and resume.\nThank you for using HireSphere.\nBest Regards,\nHireSphere Team"""
            from_applicant = from_mail
            to_admin = [request.user.email]
            print("This is The email: ",request.user.email)
            send_mail(subject=subadmin,message=msg2admin,from_email=from_applicant,recipient_list=to_admin)
            return redirect("browse_jobs")

    else:
        fm = applyjob_form()
        print("Something Went Wrong!")

    return render(request, "apply_job.html", {
        "job": selected_job,
        "profile": profile,
        "form": fm
    })

@login_required(login_url="login")
def my_applications(request):
    profile = request.user.jobseeker_profile

    applications = JobApplication.objects.filter(applicant=profile)
    return render(request,"my_applications.html",{"applications":applications})

@login_required(login_url="login")
def manage_jobs(request):
    if request.user.role != "recruiter":
        return redirect("login")
    try:
        recruiter = request.user.company
    except ObjectDoesNotExist:
        return redirect("company_regi")
    
    posted_jobs = job.objects.filter(company=recruiter)
    return render(request,"manage_jobs.html",{"posted_jobs":posted_jobs})

@login_required(login_url="login")
def edit_job(request,job_id):
    if request.user.role != "recruiter":
        return redirect("login")

    recruiter = request.user.company
    selected_job = get_object_or_404(job,id=job_id,company=recruiter)

    if request.method == "POST":
        user = updatejobform(request.POST,instance=selected_job)
        if user.is_valid():
            user.save()
            print("Company Record Updated!")
            return redirect("managejobs")
        else:
            print(user.errors)
    else:
        user = updatejobform(instance=selected_job)
    return render(request,"edite_job.html",{"form":user})

@login_required(login_url="login")
def delete_job(request, job_id):

    if request.user.role != "recruiter":
        return redirect("login")

    recruiter = request.user.company

    selected_job = get_object_or_404(
        job,
        id=job_id,
        company=recruiter
    )

    if request.method == "POST":
        selected_job.delete()
        print("Job Deleted Successfully!")
        return redirect("managejobs")

    return render(request, "delete_job.html", {
        "selected_job": selected_job
    })

@login_required(login_url="login")
def view_applications(request):
    if request.user.role != "recruiter":
        return redirect("login")
    job_company = request.user.company
    applications = JobApplication.objects.filter(job__company=job_company)
    return render(request,"view_applications.html",{"applications":applications})

@login_required(login_url="login")
def accepted_apli(request,appli_id):
    if request.user.role != "recruiter":
        return redirect("login")


    application = JobApplication.objects.get(id=appli_id)
    application.status = "Apccepted"
    application.save()
    print(application.applicant.user.email)
    #Application accept Email....
    sub =  "Congratulations! Your Application Has Been Accepted | HireSphere"
    msg = """Dear Candidate,\nCongratulations!\nWe are delighted to inform you that your job application has been accepted by the recruiting team.\nYour profile and application have successfully passed the initial selection process.\nThe recruiter may contact you regarding the next steps of the hiring process.\nPlease keep checking your registered email for further\nupdates and communication.\nThank you for choosing HireSphere for your career journey.\nWe wish you continued success!\nBest Regards,\nHireSphere Recruitment Team\nConnecting Talent with Opportunities."""
    from_mail = "ptestmail22@gmail.com"
    to_mail = [application.applicant.user.email]
    send_mail(subject=sub,message=msg,from_email=from_mail,recipient_list=to_mail)
    return redirect("viewapplications")

@login_required(login_url="login")
def rejected_appli(request,appli_id):
    if request.user.role != "recruiter":
        return redirect("login")

    application = JobApplication.objects.get(id=appli_id)
    application.status = "Rejected"
    application.save()
    # Application Rejected Email....
    sub = "Application Status Update | HireSphere"
    msg = """Dear Candidate,\nThank you for your interest in the opportunity and for taking the time to apply through HireSphere.\nAfter careful consideration of your application,we regret to inform you that your application has not been selected for this position.\nPlease don't be discouraged.\nWe encourage you to explore other opportunities on HireSphere that match your skills,qualifications, and career goals.\nWe sincerely appreciate your interest and wish you the very best in your future endeavors.\nThank you for choosing HireSphere.\nBest Regards,\nHireSphere Recruitment Team Connecting Talent with Opportunities."""
    from_mail = "ptestmail22@gmail.com"
    to_mail = [application.applicant.user.email]
    print(to_mail)
    send_mail(subject=sub,message=msg,from_email=from_mail,recipient_list=to_mail)
    return redirect("viewapplications")

@login_required(login_url="login")
def edit_company_profile(request):
    if request.user.role != "recruiter":
        return redirect("login")

    company_profile = companies.objects.get(recruiter=request.user)
    if request.method == "POST":
        user = updatedcompany(request.POST,request.FILES,instance=company_profile)
        if user.is_valid():
            print("Updated Company Record!")
            user.save()
            return redirect("recruiter_dash")
        else:
            print(user.errors)
    else:
        user = updatedcompany(instance=company_profile)
    return render(request,"edit_company_profile.html",{"company":company_profile})

@login_required(login_url="login")
def userlogout(request):
    logout(request)
    return redirect("login")

def company_regi(request):
    if request.method == "POST":
        user = companyform(request.POST,request.FILES)
        if user.is_valid():
            print("Company Registerd!")
            company = user.save(commit=False)
            company.recruiter = request.user
            company.save()
            return redirect("recruiter_dash")
        else:
            print("Somathing Want Wrong!")
    return render(request,"company_register.html")