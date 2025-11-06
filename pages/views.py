from django.http import HttpResponse, HttpRequest
def  salom(request : HttpRequest ) -> HttpResponse:
    natija = request.GET
    a = int(natija.get('a',0))
    b = int(natija.get('b',0))
    javop = a + b 
    return HttpResponse(f'<h1>{javop}</h1>')

def  nimagap(request : HttpRequest, nem:str  ) -> HttpResponse:
    return HttpResponse(f'<h1>Salom {nem} </h1>')

def  tajriba(request : HttpRequest) -> HttpResponse:
    kantent = '''<!doctype html>
            <html lang="uz">
            <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width,initial-scale=1">
            <title>{{ name }} — Personal sayt</title>
            <link rel="stylesheet" href="{% static 'personal/css/style.css' %}">
            </head>
            <body>
            <header class="site-header">
                <div class="container">
                <h1 class="logo">{{ name }}</h1>
                <nav class="nav">
                    <a href="#about">Men haqimda</a>
                    <a href="#works">Portfelyo</a>
                    <a href="#contact">Kontakt</a>
                </nav>
                </div>
            </header>

            <main>
                {% block content %}{% endblock %}
            </main>

            <footer class="site-footer">
                <div class="container">
                <p>&copy; {{ name }} — {{ now|date:"Y" }}</p>
                </div>
            </footer>
            </body>
            </html>
            '''
    return HttpResponse(kantent =kantent )

def  boshmenyu(request : HttpRequest) -> HttpResponse:
    return HttpResponse(f'<h1>Salom nimagap </h1>')

