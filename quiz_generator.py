import random, sys, time

# Assigning dicts by continents.
ASIA = {'China': 'Beijing', 'India': 'New Delhi', 'Japan': 'Tokyo',
		'Indonesia': 'Jakarta', 'Korea': 'Seoul', 'Pakistan': 'Islamabad',
		'Saudi Arabia': 'Riyadh', 'Thailand': 'Bangkok', 'Vietnam': 'Hanoi',
		'Turkey': 'Ankara', 'Iran': 'Tehran', 'Iraq': 'Baghdad', 'Singapore': 'Singapore'}

EUROPE = {'United Kingdom': 'London', 'France': 'Paris', 'Germany': 'Berlin',
		'Italy': 'Rome', 'Spain': 'Madrid', 'Russia': 'Moscow',
		'Ukraine': 'Kyiv', 'Poland': 'Warsaw', 'Sweden': 'Stockholm',
		'Greece': 'Athens', 'Austria': 'Vienna', 'Belgium': 'Brussels', 'Netherlands': 'Amsterdam'}

NORTH_AMERICA = {'United States': 'Washington, D.C.', 'Canada': 'Ottawa', 'Mexico': 'Mexico City', 'Cuba': 'Havana', 'Costa Rica': 'San Jose'}

SOUTH_AMERICA = {'Brazil': 'Brasília', 'Argentina': 'Buenos Aires', 'Chile': 'Santiago', 'Colombia': 'Bogotá', 'Peru': 'Lima'}

AFRICA = {'Egypt': 'Cairo', 'Nigeria': 'Abuja', 'South Africa': 'Pretoria', 'Kenya': 'Nairobi', 'Morocco': 'Rabat', 'Algeria': 'Algiers', 'Ethiopia': 'Addis Ababa'}

# Hard ones to guess.
HARD = {'Belize': 'Belmopan', 'Bhutan': 'Thimphu',
		'Liechtenstein': 'Vaduz', 'Malta': 'Valletta', 'Palau': 'Ngerulmud', 'Sri Lanka': 'Sri Jayawardenepura Kotte',
		'Burkina Faso': 'Ouagadougou', 'Brunei': 'Bandar Seri Begawan', 'Comoros': 'Moroni', 'Mauritania': 'Nouakchott', 'Suriname': 'Paramaribo', 'Tonga': "Nuku'alofa"}

combined = ASIA | EUROPE | NORTH_AMERICA | SOUTH_AMERICA | AFRICA | HARD


def random_generator(level, title, forms, quiz_per_form):
	for i in range(forms):
		# Initiating files.
		question_file = open(f'form{i + 1}.txt', 'w')
		answer_file = open(f'form_answer{i + 1}.txt', 'w')
		# appending header.
		question_file.write(f"{' ' * 20} Capital quizzes of {title}\n")
		question_file.write(f"{' ' * 30} form {i + 1}\n")
		# Shuffling capitals.
		countries = list(level.keys())
		if quiz_per_form >= len(countries):
			print("Sorry! can't generate this amount of quizzes in one form in this level because it excceeds the number of countries available..")
			sys.exit()
		random.shuffle(countries)
		# Generating and appending.
		# looping {quiz_per_form} times.
		for num in range(quiz_per_form):
			# Fetching the correct answer.
			correct_answer = level[countries[num]]
			# Sampling 4 wrong answers.
			wrong_answers = list(combined.values())
			del wrong_answers[wrong_answers.index(correct_answer)]
			wrong_answers = random.sample(wrong_answers, 4)
			# Combining the correct answer with wrong answers then shuffling.
			answers_options = wrong_answers + [correct_answer]
			random.shuffle(answers_options)
			# Appending question to file.
			question_file.write(f'{num + 1}. What is the capital of {countries[num]}?\n')
			# Appending answer options to file.
			for j in range(len(answers_options)):
				question_file.write(f"{' ' * 5}{'ABCDE'[j]}. {answers_options[j]}\n")
			# Appending correct answer to answer file.
			answer_file.write(f"{num + 1}. {'ABCDE'[answers_options.index(correct_answer)]}\n")
		question_file.close()
		answer_file.close()

	print('Done.\nCheck Current file folder.')

# User interactions.
levels = {
	1: (ASIA, 'Asia'),
	2: (EUROPE, 'Europe'),
	3: (NORTH_AMERICA, 'North America'),
	4: (SOUTH_AMERICA, 'SOUTH_AMERICA'),
	5: (AFRICA, 'Africa'),
	6: (HARD, 'Hard ones to guess')
}

print('Choose which level you want:')
print("1. Asia (Easy)\n2. Europe (Easy)\n3. North America (Easy)\n4. South America (Easy)\n5. Africa (Medium)\n6. Hard (mixed)\n")
try:
	level = int(input('Select by number:  '))
	if level in levels.keys():
		forms = int(input('How many forms do you want: '))
		if forms < 1:
			print('Illogical value\nExiting...')
			sys.exit()
		quiz_per_form = int(input('How many quizzes do you want in each form?  '))
		if quiz_per_form < 1:
			print('Illogical value\nExiting...')
			sys.exit()
		random_generator(levels[level][0], levels[level][1], forms, quiz_per_form)
	else:
		print('Invalid choice.')
		time.sleep(1)
		print('Exiting...')
except ValueError:
	print('Not a number')
	sys.exit()



	