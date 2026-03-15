from django.shortcuts import get_object_or_404, render

from .models import Program


def program_list(request):
	programs = Program.objects.all()
	return render(request, 'programs/program_list.html', {'programs': programs})


def program_detail(request, pk):
	program = get_object_or_404(
		Program.objects.prefetch_related('program_courses__course'),
		pk=pk,
	)
	return render(request, 'programs/program_detail.html', {'program': program})
