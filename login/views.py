from django.shortcuts import render

# Create your views here.


from django.shortcuts import render
from .forms import LoginForm

def email(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            return render(request, 'email.html', {
                'email': email,
                'message' : f"Thank You: {email}"
            })
    else:
        form = LoginForm()  

    return render(request, 'index.html', {'form': form})
