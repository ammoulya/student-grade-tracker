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