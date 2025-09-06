from django import forms
from .models import ContactMessage

# # --------- WAY 2 (forms.Form) ----------
# class ContactForm(forms.Form):
#     name = forms.CharField(label="Your Name", max_length=100, required=True)
#     email = forms.EmailField(label="Email", required=True)
#     subject = forms.CharField(label="Subject", max_length=150, required=False)
#     message = forms.CharField(label="Message", widget=forms.Textarea, required=True)

    # --------- WAY 3 (ModelForm) ----------
class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]