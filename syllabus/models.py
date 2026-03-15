from django.db import models

from courses.models import Course


class BaseSyllabusItem(models.Model):
	course = models.ForeignKey(Course, on_delete=models.CASCADE)
	order_no = models.PositiveIntegerField('Thứ tự', default=1)
	is_english = models.BooleanField('Nội dung tiếng Anh', default=False)

	class Meta:
		abstract = True
		ordering = ['order_no', 'id']


class CourseGoal(BaseSyllabusItem):
	code = models.CharField('Mã mục tiêu', max_length=20, blank=True)
	goal = models.TextField('Mục tiêu')
	goal_en = models.TextField('Mục tiêu (EN)', blank=True)

	class Meta(BaseSyllabusItem.Meta):
		verbose_name = 'Mục tiêu học phần'
		verbose_name_plural = 'Mục tiêu học phần'

	def __str__(self):
		return self.code or f'Goal #{self.pk}'


class LearningOutcome(BaseSyllabusItem):
	code = models.CharField('Mã chuẩn đầu ra', max_length=20)
	outcome = models.TextField('Chuẩn đầu ra')
	outcome_en = models.TextField('Chuẩn đầu ra (EN)', blank=True)

	class Meta(BaseSyllabusItem.Meta):
		verbose_name = 'Chuẩn đầu ra học phần'
		verbose_name_plural = 'Chuẩn đầu ra học phần'

	def __str__(self):
		return self.code


class LearningOutcomeMapping(BaseSyllabusItem):
	learning_outcome = models.ForeignKey(
		LearningOutcome,
		on_delete=models.CASCADE,
		related_name='goal_mappings',
	)
	course_goal = models.ForeignKey(
		CourseGoal,
		on_delete=models.CASCADE,
		related_name='outcome_mappings',
	)
	note = models.CharField('Ghi chú', max_length=255, blank=True)
	note_en = models.CharField('Ghi chú (EN)', max_length=255, blank=True)

	class Meta(BaseSyllabusItem.Meta):
		verbose_name = 'Liên kết mục tiêu - chuẩn đầu ra'
		verbose_name_plural = 'Liên kết mục tiêu - chuẩn đầu ra'

	def __str__(self):
		return f'{self.learning_outcome.code} -> {self.course_goal.code}'


class CourseAssessment(BaseSyllabusItem):
	component = models.CharField('Thành phần đánh giá', max_length=255)
	component_en = models.CharField('Thành phần đánh giá (EN)', max_length=255, blank=True)
	weight = models.DecimalField('Trọng số (%)', max_digits=5, decimal_places=2)
	method = models.TextField('Phương pháp đánh giá', blank=True)
	method_en = models.TextField('Phương pháp đánh giá (EN)', blank=True)

	class Meta(BaseSyllabusItem.Meta):
		verbose_name = 'Đánh giá học phần'
		verbose_name_plural = 'Đánh giá học phần'

	def __str__(self):
		return f'{self.component} ({self.weight}%)'


class TeachingPlan(models.Model):
	course = models.ForeignKey(
		Course,
		on_delete=models.CASCADE,
		related_name='teaching_plans',
	)
	week = models.PositiveSmallIntegerField('Tuần')
	topic = models.TextField('Nội dung giảng dạy')
	topic_en = models.TextField('Nội dung giảng dạy (EN)', blank=True)
	activity = models.TextField('Hoạt động học tập', blank=True)
	activity_en = models.TextField('Hoạt động học tập (EN)', blank=True)
	output = models.TextField('Chuẩn đầu ra liên quan', blank=True)
	output_en = models.TextField('Chuẩn đầu ra liên quan (EN)', blank=True)
	is_english = models.BooleanField('Nội dung tiếng Anh', default=False)

	class Meta:
		ordering = ['week', 'id']
		verbose_name = 'Kế hoạch giảng dạy'
		verbose_name_plural = 'Kế hoạch giảng dạy'

	def __str__(self):
		return f'Week {self.week}'


class ReferenceMaterial(BaseSyllabusItem):
	title = models.CharField('Tài liệu tham khảo', max_length=255)
	title_en = models.CharField('Tài liệu tham khảo (EN)', max_length=255, blank=True)
	link = models.URLField('Đường dẫn', blank=True)

	class Meta(BaseSyllabusItem.Meta):
		verbose_name = 'Tài liệu tham khảo'
		verbose_name_plural = 'Tài liệu tham khảo'

	def __str__(self):
		return self.title


class CoursePolicy(BaseSyllabusItem):
	policy = models.TextField('Quy định học phần')
	policy_en = models.TextField('Quy định học phần (EN)', blank=True)

	class Meta(BaseSyllabusItem.Meta):
		verbose_name = 'Quy định học phần'
		verbose_name_plural = 'Quy định học phần'

	def __str__(self):
		return f'Policy #{self.pk}'
