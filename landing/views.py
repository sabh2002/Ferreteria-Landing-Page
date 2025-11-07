from django.shortcuts import render, redirect
from .forms import ContactForm
from django.contrib import messages

def home(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Gracias — tu consulta ha sido enviada. Te contactaremos pronto.')
            return redirect('home')
    else:
        form = ContactForm()
    return render(request, 'landing/home.html', {'form': form})
