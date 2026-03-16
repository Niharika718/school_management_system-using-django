from django.shortcuts import render,redirect
from app1.models import stu_data,tea_data
from app1.forms import stu_form,tea_form
# Create your views here.
def stu_rec(request):
    data=stu_data.objects.all()
    context={
        'data':data
    }
    return render(request,'app1template/newstu.html',context)


def tea_rec(request):
    data=tea_data.objects.all()
    context={
        'data':data
    }
    return render(request,'app1template/newtea.html',context)

# ---------crud operations--------------------------------------------------

def new_stu(request):
    form=stu_form()
    if request.method=='POST':
        form=stu_form(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('stu_details')
        else:
            print(form.errors)
    else:
        form=stu_form()        
    context={
        'form':form
    }   
    return render(request,'app1template/stuform.html',context)     


def update_stu(request,id):
    data=stu_data.objects.get(id=id)

    if request.method=='POST':
        form=stu_form(request.POST,request.FILES,instance=data)
        if form.is_valid():
            form.save()
            return redirect('stu_details')
    else:
        form=stu_form(instance=data)
    context={
            'form':form
    }    

    return render(request,'app1template/stuform.html',context)

def delete_stu(request,id):
    data=stu_data.objects.get(id=id)
    data.delete()
    return redirect('stu_details')

#-------------crub on teacher---------------------
def new_tea(request):
    form=tea_form()
    if request.method=='POST':
        form=tea_form(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('tea_details')
        else:
            print(form.errors)
    context={
        'form':form
    }   
    return render(request,'app1template/teaform.html',context)     


def update_tea(request,id):
    data=tea_data.objects.get(id=id)

    if request.method=='POST':
        form=tea_form(request.POST,request.FILES,instance=data)
        if form.is_valid():
            form.save()
            return redirect('tea_details')
    else:
        form=tea_form(instance=data)
    context={
            'form':form
    }    

    return render(request,'app1template/teaform.html',context)

def delete_tea(request,id):
    data=tea_data.objects.get(id=id)
    data.delete()
    return redirect('tea_details')