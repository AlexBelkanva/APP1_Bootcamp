from prettytable import PrettyTable
import random
import time
import threading
from collections import Counter

PHI = (1 + 5 ** 0.5) / 2
all_threads_finished = threading.Event()


class Students:
	def __init__(self, name, gender):
		self.name = name
		self.gender = gender
		self.status = "Очередь"
		self.time_of_exam = 0
		self.question = []


class Examiners:
	def __init__(self, name, gender):
		self.name = name
		self.gender = gender
		self.status = 'free'
		self.len_name = len(name)
		self.current_student = None
		self.total_students = 0
		self.failed_students = 0
		self.work_time = 0
		self.lunch_time = 0


class Questions:
	def __init__(self, text):
		self.text = text
		self.words = text.split()


class Exam:
	def __init__(self):
		self.num_of_student = 0
		self.num_of_failes = 0
		self.best_answer = []


def exam_work(student_list, examiner, questions_list, exam):
	if examiner.work_time >= 30 and examiner.lunch_time == 0:  # ланч, если прошло 30 сек
		examiner.lunch_time = random.randint(12, 18)
		time.sleep(examiner.lunch_time)
	for student in student_list:
		if student.status == 'Очередь':
			start = time.time()
			examiner.current_student = student.name
			student.status = 'Сдает'
			time.sleep(len(examiner.name) + random.randint(-1, 1))
			if calculate_exam_probabilities(student, questions_list) >= 2:
				student.status = 'Сдал'
			else:
				student.status = 'Не сдал'
				examiner.failed_students += 1
				exam.num_of_failes += 1
			finish = time.time()
			examiner.total_students += 1
			examiner.work_time += round(finish - start, 2)
			student.time_of_exam = round(finish - start, 2)


def calculate_golden_ratio_probabilities(words_count):
	probabilities = []
	remaining_probability = 1
	for i in range(words_count):
		if i != words_count - 1:
			result = remaining_probability / PHI
			probabilities.append(result)
			remaining_probability -= result
		else:
			probabilities.append(remaining_probability)
	return probabilities


def calculate_exam_probabilities(student, questions_list):
	result = 0
	# настроение преподавателей
	mood_probabilities = [1 / 8, 1 / 4, 5 / 8]
	mood = random.choices(['bad', 'good', 'neutral'], weights=mood_probabilities, k=1)[0]
	if mood == 'good':
		result = 3
	elif mood == 'neutral':
		for i in range(3):
			question = random.choice(questions_list)
			words_count = len(question.words)
			probabilities = calculate_golden_ratio_probabilities(words_count)
			student_answer = random.choices(question.words, weights=probabilities, k=1)[0]
			examiner_answer = examiner_choice(question.words, probabilities)
			if student_answer in examiner_answer:
				result += 1

				exam.best_answer.append(question.text)
	else:
		result = 0
	return result


def examiner_choice(words, probabilities, q=1 / 3):
	# слова, выбранные экзаминатором
	chosen_words = []
	first_word = random.choices(words, weights=probabilities, k=1)[0]
	chosen_words.append(first_word)

	while random.random() <= q:
		remaining_words = [word for word in words if word not in chosen_words]
		remaining_probs = [prob for word, prob in zip(words, probabilities) if word not in chosen_words]

		if not remaining_words:
			break
		next_word = random.choices(remaining_words, weights=remaining_probs, k=1)[0]
		chosen_words.append(next_word)
	return chosen_words


def read_students_file(file_name):
	students = []
	exam = Exam()
	with open(file_name, 'r', encoding='utf-8') as f:
		for line in f:
			name, gender = line.strip().split()
			student = Students(name, gender)
			students.append(student)
			exam.num_of_student += 1
	return students, exam


def read_examiners_file(file_name):
	examiners = []
	with open(file_name, 'r', encoding='utf-8') as f:
		for line in f:
			name, gender = line.strip().split()
			examiner = Examiners(name, gender)
			examiners.append(examiner)
	return examiners


def read_questions_file(file_name):
	questions = []
	with open(file_name, 'r', encoding='utf-8') as f:
		for line in f:
			question = Questions(line.strip())
			questions.append(question)
	return questions


def create_Students_table(table_name, students_list):
	table_name.field_names = ["Student_name", "Status", "Time"]
	# порядок статусов
	status_order = {
		"Сдает": 1,
		"Очередь": 2,
		"Сдал": 3,
		"Не сдал": 4
	}

	sorted_students = sorted(students_list, key=lambda student: status_order[student.status])

	for student in sorted_students:
		status_to_display = "Очередь" if student.status == "Сдает" else student.status
		table_name.add_row([student.name, status_to_display, student.time_of_exam])


def create_Examiners_table(table_name, examiners_list, students_list):
	table_name.field_names = ["Examiner_name", "Gender",
							  "Len_name", "Current_student", "Total_students",
							  "Failed_students", "Work_time", "Lunch_time"]

	for examiner in examiners_list:
		table_name.add_row([examiner.name, examiner.gender,
							examiner.len_name, random.choice(students_list).name,
							examiner.total_students, examiner.failed_students,
							examiner.work_time, examiner.lunch_time])


def create_question_table(table_name, question_list):
	table_name.field_names = ["Line", "Words"]
	for line in question_list:
		table_name.add_row([line.text, line.words])


def create_final_table(table_name, examiner_list, student_list):
	table_name.field_names = ["Преподаватель", "Текущий студент",
							  "Всего студентов", "Провалило", "Время работы"]

	for examiner in examiner_list:
		table_name.add_row([examiner.name, examiner.current_student, examiner.total_students,
							examiner.failed_students, examiner.work_time])


def reset_student_final_tables(student_table, final_table):
	student_table.clear_rows()
	final_table.clear_rows()


def update_tables_periodically(student_table, final_table, students_list, examiners_list, start_time):
	while not all_threads_finished.is_set():
		current_time = time.time() - start_time

		create_Students_table(student_table, students_list)
		create_final_table(final_table, examiners_list, students_list)

		# Вывод текущего времени и таблиц
		print(student_table)
		print(final_table)
		print(
			f'Осталось в очереди: {sum(1 for student in students_list if student.status == "Очередь" or student.status == "Сдает")} из {len(students_list)}')
		print(f'Время с момента начала экзамена: {current_time:.1f} секунд')

		reset_student_final_tables(student_table, final_table)
		time.sleep(3)  # обновление каждые 3 секунды


def best_students(student_list):
	if not student_list:
		return 0
	best_students = []
	if exam.num_of_failes != exam.num_of_student:
		min_time = min(student.time_of_exam for student in student_list if student.status == 'Сдал')
		for student in student_list:
			if student.time_of_exam == min_time and student.status == 'Сдал':
				best_students.append(student.name)

	return ', '.join(best_students)


def worst_students(student_list):
	if not student_list:
		return 0
	worst_students = []
	if exam.num_of_failes > 0:
		min_time = min(student.time_of_exam for student in student_list if student.status == 'Не сдал')
		for student in student_list:
			if student.time_of_exam == min_time and student.status == 'Не сдал':
				worst_students.append(student.name)

	return ', '.join(worst_students)


def best_examiners(examiners_list):
	if not examiners_list:
		return 0
	best_examiners = []
	best = min(round((examiner.failed_students * 100 / examiner.total_students)) for examiner in examiners_list)
	for examiner in examiners_list:
		if round(examiner.failed_students * 100 / examiner.total_students) == best:
			best_examiners.append(examiner.name)
	return ', '.join(best_examiners)


def best_question(exam):
	count = Counter(exam.best_answer)
	max_count = max(count.values())

	most_common_elements = [element for element, cnt in count.items() if cnt == max_count]
	return ', '.join(most_common_elements)


def is_exam_success(exam):
	if (100 * exam.num_of_failes / exam.num_of_student) < 15:  # правильно ответихших больше 85%
		return "Экзамен удался"
	else:
		return "Экзамен не удался"


if __name__ == "__main__":
	student_table = PrettyTable()
	final_table = PrettyTable()


	students_file = 'students.txt'
	examiners_file = 'examiners.txt'
	questions_file = 'questions.txt'

	students_list, exam = read_students_file(students_file)
	examiners_list = read_examiners_file(examiners_file)
	questions_list = read_questions_file(questions_file)

	start_time = time.time()  # Время начала экзамена

	# поток для обновления таблиц
	update_thread = threading.Thread(target=update_tables_periodically,
									 args=(student_table, final_table, students_list, examiners_list, start_time),
									 daemon=True)
	update_thread.start()

	threads = []
	for examiner in examiners_list:
		thread = threading.Thread(target=exam_work, args=(students_list, examiner, questions_list, exam))
		thread.start()
		threads.append(thread)

	for thread in threads:
		thread.join()

	all_threads_finished.set()

	total_exam_time = time.time() - start_time  # время экзамена !! не перемещать!

	update_thread.join()

	create_Students_table(student_table, students_list)
	create_final_table(final_table, examiners_list, students_list)

	print(student_table)
	print(final_table)

	print(f"Время с момента начала экзамена и до момента и его завершения: {total_exam_time:.1f} секунд")
	print(f"Имена лучших студентов: {best_students(students_list)}")
	print(f"Имена лучших экзаменаторов: {best_examiners(examiners_list)}")
	print(f"Имена студентов, которых после экзамена отчислят: {worst_students(students_list)}")
	print(f"Лучшие вопросы: {best_question(exam)}")
	print(is_exam_success(exam))
