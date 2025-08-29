from django.shortcuts import render
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from .models import Student

# Create your views here.

class StudentListView(ListView):
    model=Student
    template_name='student_list.html'
    context_object_name='students'

class StudentDetailView(DetailView):
    model=Student
    template_name='student_detail.html'

class StudentCreateView(CreateView):
    model=Student
    template_name='student_form.html'
    fields=['name','roll_no','course','age']

class StudentUpdateView(UpdateView):
    model=Student
    template_name='student_form.html'
    fields=['name','roll_no','course','age']

class StudentDeleteView(DeleteView):
    model=Student
    template_name='student_confirm_delete.html'
    success_url='/students/'
