from django.shortcuts import render

def home(request):
    context = {
        'name': 'Your Name',
        'skills': ['Python', 'Django', 'HTML', 'CSS']
    }
    return render(request, 'home.html', context)


def projects(request):
    projects = ['ATM System', 'Result Management', 'Bus Ticket System']

    context = {
        'projects': projects
    }

    return render(request, 'project.html', context)


def contact(request):
    context = {
        'email': 'yourname@gmail.com',
        'phone': '01XXXXXXXXX'
    }
    return render(request, 'contact.html', context)