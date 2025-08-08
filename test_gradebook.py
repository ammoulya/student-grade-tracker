import unittest

# Including the Gradebook class directly for testing
class Gradebook:
    def __init__(self, passing_threshold: float = 60) -> None:
        self._students = {}
        self._grades = {}
        self._passing_threshold = passing_threshold

    def add_student(self, student_id: str, student_name: str) -> None:
        if student_id in self._students:
            raise ValueError(f"Student ID '{student_id}' already exists.")
        self._students[student_id] = student_name
        self._grades[student_id] = {}

    def add_grade(self, student_id: str, subject: str, grade: int) -> None:
        if student_id not in self._students:
            raise ValueError(f"Student ID '{student_id}' does not exist.")
        if not isinstance(grade, int) or grade < 0 or grade > 100:
            raise ValueError(f"Grade must be an integer between 0 and 100 inclusive. Got: {grade}")
        if subject not in self._grades[student_id]:
            self._grades[student_id][subject] = []
        self._grades[student_id][subject].append(grade)

    def get_student_average(self, student_id: str) -> float:
        if student_id not in self._students:
            raise ValueError(f"Student ID '{student_id}' does not exist.")
        subjects = self._grades.get(student_id, {})
        total_sum = 0
        count = 0
        for grades in subjects.values():
            total_sum += sum(grades)
            count += len(grades)
        if count == 0:
            return 0.0
        return total_sum / count

    def get_top_performer(self, subject: str) -> tuple[str | None, float]:
        top_student = None
        top_average = 0.0
        found_any = False
        for student_id, subjects in self._grades.items():
            if subject in subjects and subjects[subject]:
                found_any = True
                grades = subjects[subject]
                avg = sum(grades) / len(grades)
                if avg > top_average:
                    top_average = avg
                    top_student = student_id
        if not found_any:
            return (None, 0.0)
        return (top_student, top_average)

    def list_failing_students(self) -> list[tuple[str, str, float]]:
        failing = []
        for student_id, student_name in self._students.items():
            avg = self.get_student_average(student_id)
            if avg < self._passing_threshold:
                failing.append((student_id, student_name, avg))
        return failing

    def get_class_average_per_subject(self) -> dict[str, float]:
        subject_totals = {}
        subject_counts = {}
        for subjects in self._grades.values():
            for subject, grades in subjects.items():
                if grades:
                    subject_totals[subject] = subject_totals.get(subject, 0) + sum(grades)
                    subject_counts[subject] = subject_counts.get(subject, 0) + len(grades)
        averages = {}
        for subject, total in subject_totals.items():
            count = subject_counts[subject]
            averages[subject] = total / count if count > 0 else 0.0
        return averages

    def get_all_students(self) -> list[tuple[str, str]]:
        return list(self._students.items())


class TestGradebook(unittest.TestCase):
    def setUp(self):
        self.gb = Gradebook()

    def test_add_student_and_get_all_students(self):
        self.gb.add_student('1', 'Alice')
        self.gb.add_student('2', 'Bob')
        self.assertIn(('1', 'Alice'), self.gb.get_all_students())
        self.assertIn(('2', 'Bob'), self.gb.get_all_students())

    def test_add_student_duplicate_raises(self):
        self.gb.add_student('1', 'Alice')
        with self.assertRaises(ValueError):
            self.gb.add_student('1', 'Alicia')

    def test_add_grade_and_get_student_average(self):
        self.gb.add_student('1', 'Alice')
        self.gb.add_grade('1', 'Math', 80)
        self.gb.add_grade('1', 'Math', 90)
        self.gb.add_grade('1', 'Science', 70)
        average = self.gb.get_student_average('1')
        expected = (80 + 90 + 70) / 3
        self.assertAlmostEqual(average, expected)

    def test_add_grade_invalid_student_raises(self):
        with self.assertRaises(ValueError):
            self.gb.add_grade('42', 'Math', 90)

    def test_add_grade_invalid_grade_raises(self):
        self.gb.add_student('1', 'Alice')
        with self.assertRaises(ValueError):
            self.gb.add_grade('1', 'Math', -1)
        with self.assertRaises(ValueError):
            self.gb.add_grade('1', 'Math', 101)
        with self.assertRaises(ValueError):
            self.gb.add_grade('1', 'Math', 50.5)

    def test_get_student_average_unknown_student_raises(self):
        with self.assertRaises(ValueError):
            self.gb.get_student_average('99')

    def test_get_student_average_no_grades(self):
        self.gb.add_student('1', 'Alice')
        self.assertEqual(self.gb.get_student_average('1'), 0.0)

    def test_get_top_performer(self):
        self.gb.add_student('1', 'Alice')
        self.gb.add_student('2', 'Bob')
        self.gb.add_grade('1', 'Math', 90)
        self.gb.add_grade('1', 'Math', 80)
        self.gb.add_grade('2', 'Math', 95)
        top_student, top_avg = self.gb.get_top_performer('Math')
        self.assertEqual(top_student, '2')
        self.assertAlmostEqual(top_avg, 95)

    def test_get_top_performer_no_grades(self):
        self.gb.add_student('1', 'Alice')
        top_student, top_avg = self.gb.get_top_performer('History')
        self.assertIsNone(top_student)
        self.assertEqual(top_avg, 0.0)

    def test_list_failing_students(self):
        gb = Gradebook(passing_threshold=60)
        gb.add_student('1', 'Alice')
        gb.add_student('2', 'Bob')
        gb.add_student('3', 'Charlie')
        gb.add_grade('1', 'Math', 50)
        gb.add_grade('1', 'Science', 55)
        gb.add_grade('2', 'Math', 60)
        gb.add_grade('3', 'Math', 80)
        failers = gb.list_failing_students()
        self.assertIn(('1', 'Alice', 52.5), failers)
        self.assertNotIn(('2', 'Bob', 60.0), failers)
        self.assertNotIn(('3', 'Charlie', 80.0), failers)

    def test_get_class_average_per_subject(self):
        self.gb.add_student('1', 'Alice')
        self.gb.add_student('2', 'Bob')
        self.gb.add_grade('1', 'Math', 90)
        self.gb.add_grade('1', 'Science', 70)
        self.gb.add_grade('2', 'Math', 80)
        self.gb.add_grade('2', 'Science', 60)
        averages = self.gb.get_class_average_per_subject()
        self.assertAlmostEqual(averages['Math'], (90+80)/2)
        self.assertAlmostEqual(averages['Science'], (70+60)/2)

    def test_get_class_average_per_subject_no_grades(self):
        self.assertEqual(self.gb.get_class_average_per_subject(), {})

if __name__ == '__main__':
    unittest.main()