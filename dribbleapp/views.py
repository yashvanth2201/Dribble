from django.shortcuts import render

def home(request):

    designs = [
        {
            'title': 'Creative Website Design',
            'designer': 'Alex Morgan',
            'likes': '2.4k',
            'image': 'https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=600'
        },
        {
            'title': 'Mobile App Design',
            'designer': 'John Smith',
            'likes': '1.8k',
            'image': 'https://images.unsplash.com/photo-1512941937669-90a1b58e7e9c?w=600'
        },
        {
            'title': 'Dashboard UI Design',
            'designer': 'Sarah Wilson',
            'likes': '3.2k',
            'image': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600'
        },
        {
            'title': 'Modern Branding',
            'designer': 'David Lee',
            'likes': '1.5k',
            'image': 'https://images.unsplash.com/photo-1634942536790-253d7f5f5b4a?w=600'
        },
        {
            'title': 'Creative Workspace',
            'designer': 'Emma Davis',
            'likes': '4.1k',
            'image': 'https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=600'
        },
        {
            'title': 'Minimal Website',
            'designer': 'Oliver Brown',
            'likes': '2.7k',
            'image': 'https://images.unsplash.com/photo-1507238691740-187a5b1d37b8?w=600'
        }
    ]

    return render(request, 'dribbleapp/index.html', {
        'designs': designs
    })