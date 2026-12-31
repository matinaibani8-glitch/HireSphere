from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("",views.index,name="home"),
    path('signup/',views.signup,name="signup"),
    path("jobseeker/",views.jobseeker_profile,name="jobseeker"),
    path("login/",views.login,name="login"),
    path("jobseeker_dash/",views.jobseeker_dashboard,name="jobseeker_dash"),
    path("browse_jobs/",views.browse_job,name="browse_jobs"),
    path("jobpost/",views.jobpost,name="jobpost"),
    path("recruiter_dashboard/", views.recruiter_dashboard, name="recruiter_dash"),
    path("myprofile/",views.myprofile,name="myprofile"),
    path("updateprofile/",views.updateprofile,name="update_profile"),
    path("apply_job/<int:job_id>/",views.apply_job,name="apply"),
    path("my_applications/",views.my_applications,name="myapplications"),
    path("manage_jobs/",views.manage_jobs,name="managejobs"),
    path("edit_job/<int:job_id>/",views.edit_job,name="editjob"),
    path("delete_job/<int:job_id>/", views.delete_job, name="deletejob"),
    path("view_applications/",views.view_applications,name="viewapplications"),
    path("accepted/<int:appli_id>/",views.accepted_apli,name="accepted"),
    path("rejected/<int:appli_id>/",views.rejected_appli,name="rejected"),
    path("edit_company/",views.edit_company_profile,name="company_profile"),
    path("company_regi/",views.company_regi,name="company_regi"),
    path("logout/",views.userlogout,name="logout"),
]