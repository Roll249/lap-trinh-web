from django.db import models

from courses.models import Course


class Program(models.Model):
	code = models.CharField('Mã chương trình', max_length=50, unique=True)
	name = models.CharField('Tên chương trình', max_length=255)
	name_en = models.CharField('Tên chương trình (EN)', max_length=255, blank=True)
	degree_level = models.CharField('Bậc đào tạo', max_length=100, blank=True)
	description = models.TextField('Mô tả chương trình', blank=True)
	description_en = models.TextField('Mô tả chương trình (EN)', blank=True)

	class Meta:
		ordering = ['code']
		verbose_name = 'Chương trình'
		verbose_name_plural = 'Chương trình'

	def __str__(self):
		return f'{self.code} - {self.name}'


class ProgramCourse(models.Model):
	program = models.ForeignKey(
		Program,
		on_delete=models.CASCADE,
		related_name='program_courses',
	)
	course = models.ForeignKey(
		Course,
		on_delete=models.CASCADE,
		related_name='program_links',
	)
	semester = models.PositiveSmallIntegerField('Học kỳ', default=1)
	order_no = models.PositiveIntegerField('Thứ tự trong CTĐT', default=1)
	is_required = models.BooleanField('Là học phần bắt buộc', default=True)

	class Meta:
		ordering = ['program', 'semester', 'order_no']
		unique_together = ('program', 'course')
		verbose_name = 'Chi tiết học phần trong chương trình'
		verbose_name_plural = 'Chi tiết học phần trong chương trình'

	def __str__(self):
		return f'{self.program.code} - {self.course.code}'
