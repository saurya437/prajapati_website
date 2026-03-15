from django.shortcuts import render, redirect
from django.contrib import messages
from .models import GalleryImage, Volunteer
from .models import StudentHelp
from .models import ContactMessage
from .models import Donation
from .models import News
import re
def clean_html(text):

    clean = re.compile('<.*?>')

    return re.sub(clean, '', text)


def home(request):

    images = GalleryImage.objects.all()

    return render(request,'pages/index.html',{
        'images':images
    })


def join(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        city = request.POST.get("city")
        contribution = request.POST.get("contribution")
        photo = request.FILES.get("photo")

        Volunteer.objects.create(

            name=name,
            email=email,
            phone=phone,
            city=city,
            contribution=contribution,
            photo=photo

        )

        messages.success(request,"Application submitted successfully!")

        return redirect('join')

    return render(request,'pages/join.html')



# Approved Volunteers List Page


def volunteers(request):

    volunteers = Volunteer.objects.filter(approved=True)

    return render(request, 'volunteers.html', {
        'volunteers': volunteers
    })
def about(request):

    volunteers = Volunteer.objects.filter(approved=True)

    return render(request,'pages/about.html',{

        'volunteers':volunteers

    })
def gallery(request):

    images = GalleryImage.objects.all().order_by("-uploaded_at")

    return render(request,"pages/gallery.html",{

        "images":images

    })


def education(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        city = request.POST.get("city")

        education_level = request.POST.get("education_level")
        help_type = request.POST.get("help_type")

        message = request.POST.get("message")

        StudentHelp.objects.create(
            name=name,
            email=email,
            phone=phone,
            city=city,
            education_level=education_level,
            help_type=help_type,
            message=message
        )

        messages.success(request,"Request submitted successfully")

        return redirect("education")

    return render(request,"pages/education.html")

def contact(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )

        messages.success(request,"Message sent successfully")

        return redirect("contact")

    return render(request,"pages/contact.html")


def donation(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        amount = request.POST.get("amount")

        Donation.objects.create(
            name=name,
            email=email,
            phone=phone,
            amount=amount
        )

        messages.success(request,"Donation submitted successfully")

        return redirect("donation")

    return render(request,"pages/donation.html")

def news(request):

    news_list = News.objects.all().order_by("-published_date")[:25]

    trending = News.objects.all().order_by("-published_date")[:5]

    return render(request,"pages/news.html",{

        "news_list":news_list,
        "trending":trending

    })