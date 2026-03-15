from django.contrib import admin

from .models import Program, ProgramCourse


class ProgramCourseInline(admin.TabularInline):
	model = ProgramCourse
	extra = 1
	autocomplete_fields = ('course',)


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
	list_display = ('code', 'name', 'degree_level')
	search_fields = ('code', 'name', 'name_en', 'degree_level')
	inlines = (ProgramCourseInline,)


@admin.register(ProgramCourse)
class ProgramCourseAdmin(admin.ModelAdmin):
	list_display = ('program', 'course', 'semester', 'order_no', 'is_required')
	list_filter = ('semester', 'is_required', 'program')
	search_fields = ('program__code', 'program__name', 'course__code', 'course__name')
	autocomplete_fields = ('program', 'course')
