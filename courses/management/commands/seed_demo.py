from django.core.management.base import BaseCommand

from courses.models import Course
from programs.models import Program, ProgramCourse
from syllabus.models import (
    CourseAssessment,
    CourseGoal,
    CoursePolicy,
    LearningOutcome,
    LearningOutcomeMapping,
    ReferenceMaterial,
    TeachingPlan,
)


class Command(BaseCommand):
    help = 'Seed demo data for advanced course management project.'

    def handle(self, *args, **options):
        program, _ = Program.objects.get_or_create(
            code='KTPM2026',
            defaults={
                'name': 'Cử nhân Kỹ thuật phần mềm',
                'name_en': 'Software Engineering Program',
                'degree_level': 'Đại học',
                'description': 'Chương trình mẫu phục vụ thực hành.',
            },
        )

        courses = [
            {
                'code': 'SE401',
                'name': 'Kiến trúc phần mềm nâng cao',
                'name_en': 'Advanced Software Architecture',
                'credits': 3,
                'course_type': 'required',
                'department': 'Công nghệ phần mềm',
                'description': 'Học phần cung cấp nền tảng kiến trúc hiện đại.',
                'description_en': 'This course introduces modern architecture practices.',
            },
            {
                'code': 'SE402',
                'name': 'Kiểm thử tự động nâng cao',
                'name_en': 'Advanced Test Automation',
                'credits': 3,
                'course_type': 'elective',
                'department': 'Công nghệ phần mềm',
                'description': 'Học phần về framework và chiến lược kiểm thử tự động.',
                'description_en': 'This course covers frameworks and automation testing strategies.',
            },
            {
                'code': 'SE403',
                'name': 'Kỹ nghệ DevOps',
                'name_en': 'DevOps Engineering',
                'credits': 3,
                'course_type': 'elective',
                'department': 'Hệ thống thông tin',
                'description': 'Học phần tập trung CI/CD và vận hành.',
                'description_en': 'This course focuses on CI/CD and operations.',
            },
        ]

        for index, item in enumerate(courses, start=1):
            course, _ = Course.objects.update_or_create(code=item['code'], defaults=item)
            ProgramCourse.objects.update_or_create(
                program=program,
                course=course,
                defaults={
                    'semester': 7,
                    'order_no': index,
                    'is_required': item['course_type'] == 'required',
                },
            )

            goals = [
                ('G1', 'Hiểu và vận dụng kỹ thuật nâng cao cho học phần.'),
                ('G2', 'Phân tích và thiết kế giải pháp theo bối cảnh thực tế.'),
            ]
            for order_no, (code, goal_text) in enumerate(goals, start=1):
                CourseGoal.objects.update_or_create(
                    course=course,
                    code=code,
                    defaults={
                        'order_no': order_no,
                        'goal': goal_text,
                        'goal_en': f'Apply advanced techniques for {course.name_en}.',
                        'is_english': False,
                    },
                )

            outcomes = [
                ('CLO1', 'Áp dụng kiến thức để giải quyết vấn đề.'),
                ('CLO2', 'Đánh giá và tối ưu giải pháp kỹ thuật.'),
            ]
            outcome_instances = []
            for order_no, (code, text) in enumerate(outcomes, start=1):
                outcome, _ = LearningOutcome.objects.update_or_create(
                    course=course,
                    code=code,
                    defaults={
                        'order_no': order_no,
                        'outcome': text,
                        'outcome_en': f'Outcome in English for {code}.',
                        'is_english': False,
                    },
                )
                outcome_instances.append(outcome)

            course_goals = list(CourseGoal.objects.filter(course=course).order_by('order_no'))
            for order_no, outcome in enumerate(outcome_instances, start=1):
                LearningOutcomeMapping.objects.update_or_create(
                    course=course,
                    learning_outcome=outcome,
                    course_goal=course_goals[(order_no - 1) % len(course_goals)],
                    defaults={
                        'order_no': order_no,
                        'note': 'Liên kết trực tiếp',
                        'note_en': 'Direct mapping',
                        'is_english': False,
                    },
                )

            assessments = [
                ('Chuyên cần', 10, 'Điểm danh và thảo luận'),
                ('Bài tập lớn', 30, 'Làm nhóm theo sprint'),
                ('Thi cuối kỳ', 60, 'Thi tự luận kết hợp trắc nghiệm'),
            ]
            for order_no, (component, weight, method) in enumerate(assessments, start=1):
                CourseAssessment.objects.update_or_create(
                    course=course,
                    component=component,
                    defaults={
                        'order_no': order_no,
                        'weight': weight,
                        'method': method,
                        'method_en': 'Assessment method in English',
                        'component_en': f'{component} (EN)',
                        'is_english': False,
                    },
                )

            plans = [
                (1, 'Tổng quan học phần', 'Thảo luận định hướng', 'CLO1'),
                (2, 'Nội dung chuyên sâu', 'Lab + seminar', 'CLO1, CLO2'),
                (3, 'Case study thực tế', 'Thuyết trình nhóm', 'CLO2'),
            ]
            for week, topic, activity, output in plans:
                TeachingPlan.objects.update_or_create(
                    course=course,
                    week=week,
                    defaults={
                        'topic': topic,
                        'topic_en': f'{topic} (EN)',
                        'activity': activity,
                        'activity_en': f'{activity} (EN)',
                        'output': output,
                        'output_en': output,
                        'is_english': False,
                    },
                )

            ReferenceMaterial.objects.update_or_create(
                course=course,
                title='Tài liệu chính thức môn học',
                defaults={
                    'order_no': 1,
                    'title_en': 'Official course document',
                    'link': 'https://example.com',
                    'is_english': False,
                },
            )

            CoursePolicy.objects.update_or_create(
                course=course,
                order_no=1,
                defaults={
                    'policy': 'Sinh viên phải tham gia tối thiểu 80% số buổi.',
                    'policy_en': 'Students must attend at least 80% of classes.',
                    'is_english': False,
                },
            )

        self.stdout.write(self.style.SUCCESS('Seed demo data completed.'))
