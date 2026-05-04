from django.shortcuts import render, redirect
from .models import Skill
from .forms import SkillForm
from django.contrib.auth.decorators import login_required

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Skill
from .serializers import SkillSerializer

from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes




@api_view(['GET'])
@permission_classes([IsAuthenticated])
def skill_api(request):
    skills = Skill.objects.all()
    serializer = SkillSerializer(skills, many=True)
    return Response(serializer.data)

@api_view(['GET', 'PUT', 'DELETE'])
def skill_detail_api(request, skill_id):

    try:
        skill = Skill.objects.get(id=skill_id)
    except Skill.DoesNotExist:
        return Response({"error": "Skill not found"})

    if request.method == 'GET':
        serializer = SkillSerializer(skill)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = SkillSerializer(skill, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    if request.method == 'DELETE':
        skill.delete()
        return Response({"message": "Skill deleted"})

@login_required
def home(request):
    if request.method == "POST":
        form = SkillForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = SkillForm()

    show = request.GET.get('show')

    if show == 'all':
        skills = Skill.objects.all().order_by('name')
    else:
        skills = Skill.objects.filter(is_active=True).order_by('name')

    context = {
        "name": "Akhil",
        "role": "AI Engineer",
        "skills": skills,
        "form": form
    }

    return render(request, 'home.html', context)


from django.shortcuts import get_object_or_404

def delete_skill(request, skill_id):
    skill = get_object_or_404(Skill, id=skill_id)
    skill.delete()
    return redirect("/")

def edit_skill(request, skill_id):
    skill = get_object_or_404(Skill, id=skill_id)

    if request.method == "POST":
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = SkillForm(instance=skill)

    return render(request, 'edit.html', {'form': form})



def project_list(request):
    projects = Project.objects.all()
    return render(request, 'projects.html', {'projects': projects})






