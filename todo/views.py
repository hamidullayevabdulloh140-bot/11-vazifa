from django.shortcuts import render, redirect, get_object_or_404
from .models import Ads

def ads_list(request):
    ads = Ads.objects.all()
    if request.method == 'POST':
        title = request.POST.get('title')
        desc = request.POST.get('desc')
        image = request.FILES.get('image')
        Ads.objects.create(title=title, desc=desc, image=image)
        return redirect('ads_list')
    return render(request, 'ads_list.html', {'ads': ads})

def ads_update(request, pk):
    ad = get_object_or_404(Ads, pk=pk)
    if request.method == 'POST':
        ad.title = request.POST.get('title')
        ad.desc = request.POST.get('desc')
        if request.FILES.get('image'):
            ad.image = request.FILES['image']
        ad.is_active = 'is_active' in request.POST
        ad.save()
        return redirect('ads_list')
    return render(request, 'ads_update.html', {'ad': ad})

def ads_delete(request, pk):
    ad = get_object_or_404(Ads, pk=pk)
    ad.delete()
    return redirect('ads_list')
