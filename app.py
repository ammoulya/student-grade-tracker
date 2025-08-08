import gradio as gr
from gradebook import Gradebook

gradebook = Gradebook()

def add_student(student_id, student_name):
    try:
        gradebook.add_student(student_id.strip(), student_name.strip())
        return f"Student '{student_name}' with ID '{student_id}' added successfully."
    except ValueError as e:
        return str(e)

def add_grade(student_id, subject, grade):
    try:
        grade_int = int(grade)
        gradebook.add_grade(student_id.strip(), subject.strip(), grade_int)
        return f"Added grade {grade_int} for student ID '{student_id}' in subject '{subject}'."
    except ValueError as e:
        return str(e)
    except Exception:
        return "Invalid input for grade. Please enter an integer between 0 and 100."

def show_student_average(student_id):
    try:
        avg = gradebook.get_student_average(student_id.strip())
        return f"Average grade for student ID '{student_id}': {avg:.2f}"
    except ValueError as e:
        return str(e)

def show_top_performer(subject):
    subject = subject.strip()
    if not subject:
        return "Please enter a subject."
    student_id, avg = gradebook.get_top_performer(subject)
    if student_id is None:
        return f"No grades found for subject '{subject}'."
    name = gradebook._students.get(student_id, "Unknown")
    return f"Top performer in '{subject}': {name} (ID: {student_id}) with average {avg:.2f}"

def list_failing_students():
    failing = gradebook.list_failing_students()
    if not failing:
        return "No failing students."
    res = "Failing students (avg < passing threshold):\n"
    for sid, name, avg in failing:
        res += f"- {name} (ID: {sid}): {avg:.2f}\n"
    return res.rstrip()

def summary_class_averages():
    averages = gradebook.get_class_average_per_subject()
    if not averages:
        return "No grades recorded yet."
    res = "Class average per subject:\n"
    for subj, avg in averages.items():
        res += f"- {subj}: {avg:.2f}\n"
    return res.rstrip()

def list_all_students():
    students = gradebook.get_all_students()
    if not students:
        return "No students added yet."
    res = "All students:\n"
    for sid, name in students:
        res += f"- {name} (ID: {sid})\n"
    return res.rstrip()

with gr.Blocks() as demo:
    gr.Markdown("# Student Gradebook Management System Demo")

    with gr.Tab("Add Student"):
        sid_in = gr.Textbox(label="Student ID")
        name_in = gr.Textbox(label="Student Name")
        add_student_btn = gr.Button("Add Student")
        add_student_out = gr.Textbox(label="Status", interactive=False)
        add_student_btn.click(add_student, inputs=[sid_in, name_in], outputs=add_student_out)

    with gr.Tab("Add Grade"):
        sid_grade_in = gr.Textbox(label="Student ID")
        subject_in = gr.Textbox(label="Subject")
        grade_in = gr.Number(label="Grade (0-100)", precision=0)
        add_grade_btn = gr.Button("Add Grade")
        add_grade_out = gr.Textbox(label="Status", interactive=False)
        add_grade_btn.click(add_grade, inputs=[sid_grade_in, subject_in, grade_in], outputs=add_grade_out)

    with gr.Tab("Student Average"):
        sid_avg_in = gr.Textbox(label="Student ID")
        avg_btn = gr.Button("Get Average")
        avg_out = gr.Textbox(label="Average Grade", interactive=False)
        avg_btn.click(show_student_average, inputs=sid_avg_in, outputs=avg_out)

    with gr.Tab("Top Performer by Subject"):
        top_subj_in = gr.Textbox(label="Subject")
        top_btn = gr.Button("Show Top Performer")
        top_out = gr.Textbox(label="Top Performer", interactive=False)
        top_btn.click(show_top_performer, inputs=top_subj_in, outputs=top_out)

    with gr.Tab("Failing Students"):
        fail_btn = gr.Button("List Failing Students")
        fail_out = gr.Textbox(label="Failing Students", interactive=False)
        fail_btn.click(list_failing_students, inputs=None, outputs=fail_out)

    with gr.Tab("Class Averages Summary"):
        class_avg_btn = gr.Button("Show Class Averages")
        class_avg_out = gr.Textbox(label="Class Averages", interactive=False)
        class_avg_btn.click(summary_class_averages, inputs=None, outputs=class_avg_out)

    with gr.Tab("All Students"):
        all_students_btn = gr.Button("List All Students")
        all_students_out = gr.Textbox(label="Students List", interactive=False)
        all_students_btn.click(list_all_students, inputs=None, outputs=all_students_out)

if __name__ == "__main__":
    demo.launch()