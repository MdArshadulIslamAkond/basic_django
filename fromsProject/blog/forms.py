from django import forms
from .models import Post,Contact

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'class':'form-control', 'placeholder': 'Enter Title'}),
            'content': forms.TextInput(attrs={'class':'form-control', 'placeholder': 'Enter content'})
        }
        
        
class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control', 'placeholder': 'Enter Name'}),
            'email': forms.EmailInput(attrs={'class':'form-control', 'placeholder':'Enter Email'}),
            'phone': forms.NumberInput(attrs={'class':'form-control', 'placeholder':'Enter phone'}),
            'message': forms.TextInput(attrs={'class':'form-control', 'placeholder': 'Enter message'})
        }