from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Count, Sum
from .models import Country

def country_list(request):
    
    countries = Country.objects.all().order_by('name')
    
    region = request.GET.get('region')
    if region:
        countries = countries.filter(region=region)
    
    search = request.GET.get('search')
    if search:
        countries = countries.filter(name__icontains=search)
    
    paginator = Paginator(countries, 20)
    page_obj = paginator.get_page(request.GET.get('page'))
    
    regions = Country.objects.values_list('region', flat=True).distinct()
    
    return render(request, 'countries/list.html', {
        'page_obj': page_obj,
        'regions': regions,
        'region': region,
        'search': search,
    })

def country_detail(request, cca3):
    country = get_object_or_404(Country, cca3=cca3)
    return render(request, 'countries/detail.html', {'country': country})

def stats(request):
    return render(request, 'countries/stats.html', {
        'total': Country.objects.count(),
        'top_pop': Country.objects.order_by('-population')[:10],
        'top_area': Country.objects.order_by('-area')[:10],
        'regions': Country.objects.values('region').annotate(
            nb=Count('cca3'),
            pop=Sum('population')
        )
    })