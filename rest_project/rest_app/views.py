from django.core.paginator import Paginator, EmptyPage, InvalidPage, PageNotAnInteger
from django.shortcuts import render, redirect
from . models import Destination
from . serializers import *
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .forms import DestinationForm
import requests

from django.contrib import messages
from django.utils.datastructures import MultiValueDictKeyError

# Create your views here.
class DestinationCreateView(generics.ListCreateAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializers
    permission_classes = [AllowAny]

class DestinationDetailView(generics.RetrieveAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializers

class DestinationUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializers

class DestinationDeleteView(generics.DestroyAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializers


class DestinationSearchView(generics.ListAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializers

    def get_queryset(self):
        name=self.kwargs.get('Place_name')
        return Destination.objects.filter(Place_name__icontains=name)
    




def create(request):
    if request.method == 'POST':
        form = DestinationForm(request.POST,request.FILES)
        if form.is_valid():
            try:
                form.save()
                api_url = 'http://127.0.0.1:8000/create/'
                data = form.cleaned_data
                print(data)

                response = requests.post(api_url,data=data,files={'Destination_img':request.FILES['Destination_img']})

                if response.status_code == 400:
                    messages.success(request,'Destination created successfully')
                    return redirect('/')
                else:
                    messages.error(request,f'Error{response.status_code}')

            except requests.RequestException as e:
                messages.error(request,f'Error during API request {str(e)}')

        else:
            messages.error(request,'Form is not valid')

    else:
        form = DestinationForm()
    return render(request,'create.html',{'form':form})


def detail(request,id):
    api_url = f'http://127.0.0.1:8000/detail/{id}/'
    response = requests.get(api_url)
    if response.status_code == 200:
        data = response.json()
        
    return render(request,'update.html',{'destinations':data})


def update(request,id):
    if request.method == 'POST':
        name = request.POST['Place_name']
        weather = request.POST['Weather']
        location = request.POST['Location']
        link = request.POST['Link']

        print('Image url',request.FILES.get('Destination_img'))
        description = request.POST['Description']

        api_url = f'http://127.0.0.1:8000/update/{id}/'

        data = {'Place_name':name,
                'Weather':weather,
                'Location':location,
                'Link':link,
                'Description':description
                }
        files = {'Destination_img':request.FILES.get('Destination_img')}
        response = requests.put(api_url, data=data, files=files)
        if response.status_code == 200:
            messages.success(request,'Destination updated successfully')
            return redirect('/')
        else:
            messages.error(request,f'Error submitting data to the API : {response.status_code}')

    return render(request,'update.html')



# def update(request, id):
#     api_url = f'http://127.0.0.1:8000/update/{id}/'

#     response = requests.get(api_url)
#     existing_recipe_data = response.json()

#     if request.method == 'POST':
#         form = DestinationForm(request.POST, request.FILES)
#         if form.is_valid():
#             multipart_form_data = {}
#             for key, value in form.cleaned_data.items():
#                 multipart_form_data[key] = value

#             image = request.FILES['Destination_img']
#             multipart_form_data['Destination_img'] = (image.name, image, image.content_type)

               
#             response = requests.put(api_url, data=multipart_form_data, files={'image': multipart_form_data['Destination_img']})

#             if response.status_code == 200:
#                     return redirect('/')
#             else:
#                     return render(request, 'update.html', {'error': 'API request failed'}, status=500)
#     else:
           
#         form = DestinationForm(initial=existing_recipe_data)
#     return render(request,'update.html')

# def index(request):
#     if request.method == 'POST':
#         search = request.POST['search']

#         api_url = f'http://127.0.0.1:8000/search/{search}'

#         try:
#             response = requests.get(api_url)
#             print(response.status_code)

#             if response.status_code == 200:
#                 data = response.json()
#             else:
#                 data = None

#         except requests.RequestException as e:
#             data = None

#         return render(request,'index.html',{'data':data})
#     else:
#         api_url = f'http://127.0.0.1:8000/create/'

#         try:
#             response = requests.get(api_url)

#             if response.status_code == 200:
#                 data = response.json()
#                 orginal_data = data

#                 paginator = Paginator(orginal_data,6)

#                 try:
#                     page = int(request.GET.get('page',1))
#                 except:
#                     page = 1

#                 try:
#                     destinations = paginator.page(page)
#                 except(EmptyPage,InvalidPage):
#                     destinations =  Paginator.page(paginator.num_pages)

#                 context = {'orginal_data': orginal_data, 'destinations': destinations}

#                 return render(request,'index.html',context)

#             else:
#                 return render(request,'index.html',{'error message': f'error{response.status_code}'})

#         except requests.RequestException as e:
#             return render(request,'index.html',{'error message':f'error {str(e)}'})

#     return render(request,'index.html')



def index(request):
    if request.method=='POST':
        search=request.POST.get('search','')
        api_url = f'http://127.0.0.1:8000/search/{search}/'
        try:
            response = requests.get(api_url)
            if response.status_code == 200:
                data = response.json()
                return render(request, 'index.html', {'data': data})
            else:
                return render(request, 'index.html', {'error_message': f'Error: {response.status_code}'})
        except requests.RequestException as e:
            return render(request, 'index.html', {'error_message': f'Error: {str(e)}'})
        
    else:
        api_url = f'http://127.0.0.1:8000/create/'

        try:
            response = requests.get(api_url)

            if response.status_code == 200:
                original_data = response.json()

                paginator = Paginator(original_data, 6)

                page = request.GET.get('page', 1)

                try:
                    destinations = paginator.page(page)
                except PageNotAnInteger:
                    destinations = paginator.page(1)
                except EmptyPage:
                    destinations = paginator.page(paginator.num_pages)

                context = {'original_data': original_data, 'destinations': destinations}

                return render(request, 'index.html', context)

            else:
                return render(request, 'index.html', {'error_message': f'Error {response.status_code}'})

        except requests.RequestException as e:
            return render(request, 'index.html', {'error_message': f'Error {str(e)}'})

    return render(request, 'index.html')



def fetch(request,id):
    api_url = f'http://127.0.0.1:8000/detail/{id}'
    response = requests.get(api_url)
    if response.status_code == 200:
        data = response.json()
        
        return render(request,'fetch.html',{'destinations':data})
    return render(request,'fetch.html')


# def delete(request,id):
#     if request.method=='POST':
#         api_url = f'http://127.0.0.1:8000/delete/{id}'
#         response = requests.delete(api_url)

#         if response.status_code == 200:
            
#             print(f'item with id {id} has been deleted')
            

#         else:
#             print(f'failed to delete destination. status code {response.status_code}')

#         return redirect('/')
#     return render(request,)


def delete(request, id):

    if request.method=='POST':

        api_url = f'http://127.0.0.1:8000/delete/{id}'
        print(api_url)
        response = requests.delete(api_url)
        print(response)

        if response.status_code == 204:

            return redirect('index')

    return render(request,'delete.html')
