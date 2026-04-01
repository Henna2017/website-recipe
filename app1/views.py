from django.shortcuts import render,redirect
from django.views import View
from .forms import SignUpForm,LoginForm,RecipeForm,ReviewForm
from app1.models import Recipe,Review


# Create your views here.
class Home(View):
    def get(self,request):
        return render(request, 'home.html')
class Register(View):
    def post(self, request):
        form_instance = SignUpForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)
            form_instance.save()

        return redirect('app1:home')



    def get(self, request):
        form_instance=SignUpForm()
        context = {'form':form_instance}
        return render(request, 'register.html',context)
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
class Login(View):
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)

            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user and user.is_superuser == True:
                login(request,user)
                return redirect('app1:home')
            elif user and user.is_superuser == False:
                login(request,user)
                return redirect('app1:viewrecipe')
            else:
                messages.error(request,'Invalid user credentials')
                return redirect('app1:login')

    def get(self, request):
        form_instance=LoginForm()
        context = {'form':form_instance}
        return render(request, 'login.html',context)

class AddRecipe(View):
    def get(self, request):
        form_instance = RecipeForm()
        context = {'form': form_instance}

        return render(request, 'addrecipe.html', context)

    def post(self, request):
        print(request.POST)
        form_instance = RecipeForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('app1:home')
        else:
            return redirect('app1:addrecipe')
class ViewRecipe(View):
    def get(self, request):
        s=Recipe.objects.all()
        context={'recipes':s}
        return render(request, 'viewrecipe.html',context)

# class RecipeDetail(View):
#     def get(self, request,i):
#         s=Recipe.objects.get(id=i)
#         context={'recipe':s}
#
#         return render(request, 'recipedetail.html',context)
class RecipeDetail(View):
    def get(self, request, i):
        recipe = Recipe.objects.get(id=i)
        reviews = Review.objects.filter(recipe=recipe)

        context = {
            'recipe': recipe,
            'reviews': reviews
        }
        return render(request, 'recipedetail.html', context)

class AddReview(View):
    def get(self, request,i):
        form_instance = ReviewForm()
        context = {'form':form_instance}
        return render(request, 'addreview.html',context)

    def post(self, request,i):
        form_instance = ReviewForm(request.POST)
        if form_instance.is_valid():
            review=form_instance.save(commit=False)
            # assign logged-in user
            review.user = request.user

            # assign recipe (IMPORTANT)
            recipe = Recipe.objects.get(id=i)
            review.recipe = recipe
            review.save()

            return redirect('app1:viewrecipe')






class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('app1:login')