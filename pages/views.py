from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage
# from .forms import ContactForm
from .forms import ContactMessageForm

# Create your views here.

def home(request):
    return render(request, "home.html")

# --------- WAY 1 (Template Only) ----------
# def form_way1(request):
#     if request.method == "POST":
#         name = request.POST.get("name", "").strip()
#         email = request.POST.get("email", "").strip()
#         subject = request.POST.get("subject", "").strip()
#         message_text = request.POST.get("message", "").strip()

#         if name and email and message_text:
#             ContactMessage.objects.create(
#                 name=name, email=email, subject=subject, message=message_text
#             )
#             messages.success(request, "Thank you! We received your message.")
#             return redirect("form1")
#         else:
#             messages.error(request, "Please fill all required fields.")

#     return render(request, "pages/form1.html")

# --------- WAY 2 (forms.Form) ----------
# def form_way2(request):
#     if request.method == "POST":
#         form = ContactForm(request.POST)
#         if form.is_valid():
#             cd = form.cleaned_data
#             ContactMessage.objects.create(
#                 name=cd["name"],
#                 email=cd["email"],
#                 subject=cd.get("subject", ""),
#                 message=cd["message"],
#             )
#             messages.success(request, "Saved successfully.")
#             return redirect("form2")
#     else:
#         form = ContactForm()

#     return render(request, "pages/form2.html", {"form": form})

# --------- WAY 3 (ModelForm) ----------
def form_way3(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Message saved.")
            return redirect("form3")
    else:
        form = ContactMessageForm()

    return render(request, "pages/form3.html", {"form": form})