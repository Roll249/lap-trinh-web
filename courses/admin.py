from django.contrib import admin

from programs.models import ProgramCourse
from syllabus.models import (
	CourseAssessment,
	CourseGoal,
	CoursePolicy,
	LearningOutcome,
	LearningOutcomeMapping,
	ReferenceMaterial,
	TeachingPlan,
)

from .models import Course


class ProgramCourseInline(admin.TabularInline):
	model = ProgramCourse
	extra = 1
	autocomplete_fields = ('program',)


class CourseGoalInline(admin.TabularInline):
	model = CourseGoal
	extra = 1


class LearningOutcomeInline(admin.TabularInline):
	model = LearningOutcome
	extra = 1


class LearningOutcomeMappingInline(admin.TabularInline):
	model = LearningOutcomeMapping
	extra = 1


class CourseAssessmentInline(admin.TabularInline):
	model = CourseAssessment
	extra = 1


class TeachingPlanInline(admin.TabularInline):
	model = TeachingPlan
	extra = 1


class ReferenceMaterialInline(admin.TabularInline):
	model = ReferenceMaterial
	extra = 1


class CoursePolicyInline(admin.TabularInline):
	model = CoursePolicy
	extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
	list_display = ('code', 'name', 'credits', 'course_type', 'department', 'is_active')
	list_filter = ('course_type', 'is_active', 'department')
	search_fields = ('code', 'name', 'name_en', 'department', 'description')
	inlines = (
		ProgramCourseInline,
		CourseGoalInline,
		LearningOutcomeInline,
		LearningOutcomeMappingInline,
		CourseAssessmentInline,
		TeachingPlanInline,
		ReferenceMaterialInline,
		CoursePolicyInline,
	)
