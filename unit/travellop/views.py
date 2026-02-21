from django.shortcuts import redirect, render
from django.urls import reverse
from .models import Appointment

# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def blog(request):
    return render(request, 'blog.html')

def blog_details(request):
    return render(request, 'blog_details.html')

def elements(request):
    return render(request, 'elements.html')

def contact(request):
    return render(request, 'contact.html')


def appointment(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        appointment_date = request.POST.get("appointment_date", "").strip()
        appointment_time = request.POST.get("appointment_time", "").strip()
        message = request.POST.get("message", "").strip()

        if not name or not phone or not appointment_date or not appointment_time:
            return render(
                request,
                "appointment.html",
                {
                    "error": "Name, phone, date, and time are required.",
                    "form_data": request.POST,
                },
            )

        Appointment.objects.create(
            name=name,
            email=email,
            phone=phone,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            message=message,
        )
        return redirect(f"{reverse('appointment')}?success=1")

    return render(request, "appointment.html", {"success": request.GET.get("success") == "1"})


