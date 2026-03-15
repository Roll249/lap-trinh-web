from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

from programs.models import Program

from .models import Course


def _can_view_dashboard(user):
    return user.is_authenticated and (
        user.is_superuser or user.groups.filter(name__in=['Admin', 'GiangVien']).exists()
    )


def _can_export_course(user):
    return user.is_authenticated and (
        user.is_superuser or user.groups.filter(name__in=['Admin', 'GiangVien']).exists()
    )


def course_list(request):
    query = request.GET.get('q', '').strip()
    field = request.GET.get('field', 'all')
    program_id = request.GET.get('program', '')
    course_type = request.GET.get('course_type', '')
    credits_min = request.GET.get('credits_min', '')
    credits_max = request.GET.get('credits_max', '')
    status = request.GET.get('status', '')
    semester = request.GET.get('semester', '')
    sort = request.GET.get('sort', 'code_asc')
    page_number = request.GET.get('page', 1)

    courses = Course.objects.all()

    if query:
        if field == 'code':
            courses = courses.filter(code__icontains=query)
        elif field == 'name':
            courses = courses.filter(Q(name__icontains=query) | Q(name_en__icontains=query))
        elif field == 'department':
            courses = courses.filter(department__icontains=query)
        else:
            courses = courses.filter(
                Q(code__icontains=query)
                | Q(name__icontains=query)
                | Q(name_en__icontains=query)
                | Q(department__icontains=query)
                | Q(description__icontains=query)
                | Q(description_en__icontains=query)
            )

    if course_type:
        courses = courses.filter(course_type=course_type)
    if program_id:
        courses = courses.filter(program_links__program_id=program_id)
    if semester:
        courses = courses.filter(program_links__semester=semester)
    if credits_min:
        courses = courses.filter(credits__gte=credits_min)
    if credits_max:
        courses = courses.filter(credits__lte=credits_max)
    if status == 'active':
        courses = courses.filter(is_active=True)
    elif status == 'inactive':
        courses = courses.filter(is_active=False)

    sort_map = {
        'code_asc': 'code',
        'name_asc': 'name',
        'credits_desc': '-credits',
        'updated_desc': '-updated_at',
    }
    courses = courses.distinct().prefetch_related('program_links__program').order_by(sort_map.get(sort, 'code'))

    paginator = Paginator(courses, 8)
    page_obj = paginator.get_page(page_number)

    query_params = request.GET.copy()
    query_params.pop('page', None)

    context = {
        'courses': page_obj.object_list,
        'page_obj': page_obj,
        'query': query,
        'field': field,
        'program_id': program_id,
        'course_type': course_type,
        'credits_min': credits_min,
        'credits_max': credits_max,
        'status': status,
        'semester': semester,
        'sort': sort,
        'programs': Program.objects.all(),
        'query_string': query_params.urlencode(),
    }
    return render(request, 'courses/course_list.html', context)


def course_detail(request, pk):
    course = get_object_or_404(
        Course.objects.prefetch_related(
            'program_links__program',
            'coursegoal_set',
            'learningoutcome_set',
            'learningoutcomemapping_set',
            'courseassessment_set',
            'teaching_plans',
            'referencematerial_set',
            'coursepolicy_set',
        ),
        pk=pk,
    )
    can_export = _can_export_course(request.user)
    return render(request, 'courses/course_detail.html', {'course': course, 'can_export': can_export})


@login_required
@user_passes_test(_can_export_course)
def course_print(request, pk):
    course = get_object_or_404(Course, pk=pk)
    return render(request, 'courses/course_print.html', {'course': course})


@login_required
@user_passes_test(_can_export_course)
def course_pdf(request, pk):
    course = get_object_or_404(Course, pk=pk)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="{course.code}.pdf"'

    pdf = canvas.Canvas(response, pagesize=A4)
    _, height = A4
    y = height - 50

    try:
        pdfmetrics.registerFont(TTFont('DejaVuSans', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
        font_name = 'DejaVuSans'
    except Exception:
        font_name = 'Helvetica'

    pdf.setFont(font_name, 14)
    pdf.drawString(40, y, f'{course.code} - {course.name}')
    y -= 28

    pdf.setFont(font_name, 11)
    lines = [
        f'Ten EN: {course.name_en or "N/A"}',
        f'So tin chi: {course.credits}',
        f'Loai hoc phan: {course.get_course_type_display()}',
        f'Bo mon: {course.department or "N/A"}',
        'Mo ta:',
        course.description or 'Khong co mo ta.',
    ]

    for line in lines:
        if y < 60:
            pdf.showPage()
            pdf.setFont(font_name, 11)
            y = height - 50
        pdf.drawString(40, y, str(line)[:140])
        y -= 20

    pdf.showPage()
    pdf.save()
    return response


@login_required
@user_passes_test(_can_view_dashboard)
def dashboard(request):
    total_courses = Course.objects.count()
    active_courses = Course.objects.filter(is_active=True).count()
    total_programs = Program.objects.count()
    required_courses = Course.objects.filter(course_type='required').count()
    elective_courses = Course.objects.filter(course_type='elective').count()

    by_department = (
        Course.objects.values('department')
        .annotate(total=Count('id'))
        .order_by('-total', 'department')
    )
    top_linked_courses = (
        Course.objects.annotate(program_total=Count('program_links'))
        .order_by('-program_total', 'code')[:8]
    )

    department_labels = [item['department'] or 'Chưa khai báo' for item in by_department]
    department_totals = [item['total'] for item in by_department]

    context = {
        'total_courses': total_courses,
        'active_courses': active_courses,
        'total_programs': total_programs,
        'required_courses': required_courses,
        'elective_courses': elective_courses,
        'by_department': by_department,
        'top_linked_courses': top_linked_courses,
        'department_labels': department_labels,
        'department_totals': department_totals,
    }
    return render(request, 'courses/dashboard.html', context)
