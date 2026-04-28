from django.shortcuts import render, redirect
from .models import Greeting

def home(request):
    """Handle form submissions and display the homepage"""
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        
        if name:
            # Save to database
            greeting = Greeting.objects.create(name=name)
            
            # Get stats for success page
            total_greetings = Greeting.objects.count()
            recent_greetings = Greeting.objects.order_by('-created_at')[:5]
            
            context = {
                'greeting_message': f"Hello, {name}! Welcome to Django 🎉",
                'total_greetings': total_greetings,
                'recent_greetings': recent_greetings,
                'name': name
            }
            return render(request, 'greeting/success.html', context)
    
    # GET request - show the form
    total_greetings = Greeting.objects.count()
    latest_visitor = Greeting.objects.first()
    
    context = {
        'total_greetings': total_greetings,
        'latest_visitor': latest_visitor.name if latest_visitor else None
    }
    return render(request, 'greeting/home.html', context)

def all_greetings(request):
    """Display all stored greetings"""
    greetings = Greeting.objects.all().order_by('-created_at')
    return render(request, 'greeting/all_greetings.html', {'greetings': greetings})