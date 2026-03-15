from django.contrib import admin

from .models import (
	CourseAssessment,
	CourseGoal,
	CoursePolicy,
	LearningOutcome,
	LearningOutcomeMapping,
	ReferenceMaterial,
	TeachingPlan,
)


@admin.register(CourseGoal)
class CourseGoalAdmin(admin.ModelAdmin):
	list_display = ('course', 'order_no', 'code', 'is_english')
	list_filter = ('is_english', 'course')
	search_fields = ('course__code', 'course__name', 'code', 'goal')


@admin.register(LearningOutcome)
class LearningOutcomeAdmin(admin.ModelAdmin):
	list_display = ('course', 'order_no', 'code', 'is_english')
	list_filter = ('is_english', 'course')
	search_fields = ('course__code', 'course__name', 'code', 'outcome')


@admin.register(LearningOutcomeMapping)
class LearningOutcomeMappingAdmin(admin.ModelAdmin):
	list_display = ('course', 'order_no', 'learning_outcome', 'course_goal')
	list_filter = ('course',)


@admin.register(CourseAssessment)
class CourseAssessmentAdmin(admin.ModelAdmin):
	list_display = ('course', 'order_no', 'component', 'weight', 'is_english')
	list_filter = ('is_english', 'course')


@admin.register(TeachingPlan)
class TeachingPlanAdmin(admin.ModelAdmin):
	list_display = ('course', 'week', 'is_english')
	list_filter = ('is_english', 'course')
	ordering = ('course', 'week')


@admin.register(ReferenceMaterial)
class ReferenceMaterialAdmin(admin.ModelAdmin):
	list_display = ('course', 'order_no', 'title', 'is_english')
	list_filter = ('is_english', 'course')


@admin.register(CoursePolicy)
class CoursePolicyAdmin(admin.ModelAdmin):
	list_display = ('course', 'order_no', 'is_english')
	list_filter = ('is_english', 'course')
