from django.db import models


class Course(models.Model):
	class CourseType(models.TextChoices):
		REQUIRED = 'required', 'Bắt buộc'
		ELECTIVE = 'elective', 'Tự chọn'

	code = models.CharField('Mã học phần', max_length=30, unique=True)
	name = models.CharField('Tên học phần', max_length=255)
	name_en = models.CharField('Tên học phần (EN)', max_length=255, blank=True)
	credits = models.PositiveSmallIntegerField('Số tín chỉ')
	course_type = models.CharField(
		'Loại học phần',
		max_length=20,
		choices=CourseType.choices,
		default=CourseType.REQUIRED,
	)
	department = models.CharField('Bộ môn/Đơn vị phụ trách', max_length=255, blank=True)
	description = models.TextField('Mô tả', blank=True)
	description_en = models.TextField('Mô tả (EN)', blank=True)
	is_active = models.BooleanField('Đang mở', default=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['code']
		verbose_name = 'Học phần'
		verbose_name_plural = 'Học phần'

	def __str__(self):
		return f'{self.code} - {self.name}'
