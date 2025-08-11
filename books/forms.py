from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'notes']

class FeedbackForm(forms.Form):
    message = forms.CharField(widget=forms.Textarea, label='Your Message')
