from django.http import HttpResponse

def hello_view(request):
    html_foto='''
    <h1>Hello Cap Education</h1>
    <img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTr7uCqcEtDputtOXKVkSYxQn2CYTaKu4EiOWRT1dyppw&s=10">
     <br>
     <a href="/hello/contacts/">переити на страницу контактов</a>
    <video width="640" height="360" controls>
    <source srs="https://youtu.be/yp_DSPLhdo4?si=FfM6dQx4MQLJd7lj">
    </video>
'''
    return HttpResponse(html_foto)
    
def contact_view(request):
    return HttpResponse("Это страница с контактами. <a href='/hello/'>переитина на главную страницу </a>") 
