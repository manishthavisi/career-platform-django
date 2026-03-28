from django.core.management.base import BaseCommand
from games.models import Game
import json

class Command(BaseCommand):
    help = 'Seed sample coding games'

    def handle(self, *args, **kwargs):
        games_data = [
            # Beginner Games
            {
                'title': 'Python Loop Basics',
                'description': 'What does this loop output?',
                'game_type': 'code_snippet',
                'difficulty': 'beginner',
                'question': 'What will this Python code output?\n\nfor i in range(3):\n    print(i)',
                'options': json.dumps(['0\n1\n2', '1\n2\n3', '0\n1\n2\n3']),
                'correct_answer': '0\n1\n2',
                'code_snippet': 'for i in range(3):\n    print(i)',
                'explanation': 'range(3) generates numbers 0, 1, 2. The loop prints each value on a new line.',
                'detailed_information': 'Loops are fundamental in programming for repeating code blocks. The range() function creates a sequence from 0 to n-1. Understanding loops is essential for all programming tasks.',
                'reference_links': json.dumps([
                    {'title': 'Python Loops Tutorial', 'url': 'https://www.youtube.com/watch?v=94UHEutaSk8', 'platform': 'YouTube'},
                    {'title': 'Python Documentation on Loops', 'url': 'https://docs.python.org/3/tutorial/controlflow.html', 'platform': 'Python Docs'}
                ]),
                'points_reward': 10,
                'time_limit': 30,
            },
            {
                'title': 'Variable Assignment',
                'description': 'What is the value of x?',
                'game_type': 'code_snippet',
                'difficulty': 'beginner',
                'question': 'What is the value of x?\n\nx = 5 + 3 * 2',
                'options': json.dumps(['11', '16', '13']),
                'correct_answer': '11',
                'code_snippet': 'x = 5 + 3 * 2',
                'explanation': 'Following order of operations (PEMDAS), multiplication (3 * 2 = 6) happens before addition, so 5 + 6 = 11.',
                'detailed_information': 'Order of operations (PEMDAS/BODMAS) determines how expressions are evaluated. Parentheses, Exponents, Multiplication/Division, then Addition/Subtraction.',
                'reference_links': json.dumps([
                    {'title': 'Order of Operations', 'url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ', 'platform': 'YouTube'},
                    {'title': 'Python Math Operators', 'url': 'https://www.w3schools.com/python/python_operators.asp', 'platform': 'W3Schools'}
                ]),
                'points_reward': 10,
                'time_limit': 30,
            },
            {
                'title': 'String Indexing',
                'description': 'What character is at index 1?',
                'game_type': 'code_snippet',
                'difficulty': 'beginner',
                'question': 'What will this output?\n\nword = "Python"\nprint(word[1])',
                'options': json.dumps(['P', 'y', 't']),
                'correct_answer': 'y',
                'code_snippet': 'word = "Python"\nprint(word[1])',
                'explanation': 'String indexing is 0-based. Index 0 is "P", index 1 is "y".',
                'detailed_information': 'String indexing allows access to individual characters. Python uses 0-based indexing where the first character is at index 0. Understanding indexing is crucial for string manipulation.',
                'reference_links': json.dumps([
                    {'title': 'String Indexing and Slicing', 'url': 'https://www.youtube.com/watch?v=xLPuPFxSyN0', 'platform': 'YouTube'},
                    {'title': 'Python Strings', 'url': 'https://docs.python.org/3/tutorial/introduction.html#strings', 'platform': 'Python Docs'}
                ]),
                'points_reward': 10,
                'time_limit': 30,
            },
            # Intermediate Games
            {
                'title': 'List Comprehension',
                'description': 'What does this list comprehension create?',
                'game_type': 'code_snippet',
                'difficulty': 'intermediate',
                'question': 'What is the result?\n\nresult = [x**2 for x in range(4)]',
                'options': json.dumps(['[0, 1, 2, 3]', '[0, 1, 4, 9]', '[1, 4, 9, 16]']),
                'correct_answer': '[0, 1, 4, 9]',
                'code_snippet': 'result = [x**2 for x in range(4)]',
                'explanation': 'List comprehension squares each number: 0²=0, 1²=1, 2²=4, 3²=9.',
                'detailed_information': 'List comprehensions are a concise way to create lists. They are more readable and efficient than using loops. This is a key Python feature for data manipulation.',
                'reference_links': json.dumps([
                    {'title': 'List Comprehensions in Python', 'url': 'https://www.youtube.com/watch?v=3dt4OGnU5sM', 'platform': 'YouTube'},
                    {'title': 'List Comprehension Guide', 'url': 'https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions', 'platform': 'Python Docs'}
                ]),
                'points_reward': 15,
                'time_limit': 45,
            },
            {
                'title': 'Dictionary Access',
                'description': 'What value is returned?',
                'game_type': 'code_snippet',
                'difficulty': 'intermediate',
                'question': 'What will this output?\n\ndata = {"name": "Alice", "age": 25}\nprint(data.get("age"))',
                'options': json.dumps(['Alice', '25', 'None']),
                'correct_answer': '25',
                'code_snippet': 'data = {"name": "Alice", "age": 25}\nprint(data.get("age"))',
                'explanation': 'The .get() method retrieves the value associated with the key "age", which is 25.',
                'detailed_information': 'Dictionaries are key-value pairs in Python. The .get() method safely retrieves values. Understanding dictionaries is essential for working with structured data.',
                'reference_links': json.dumps([
                    {'title': 'Python Dictionaries', 'url': 'https://www.youtube.com/watch?v=XCcpzWs-CI4', 'platform': 'YouTube'},
                    {'title': 'Dictionary Documentation', 'url': 'https://docs.python.org/3/tutorial/datastructures.html#dictionaries', 'platform': 'Python Docs'}
                ]),
                'points_reward': 15,
                'time_limit': 45,
            },
            # Advanced Games
            {
                'title': 'Recursive Function',
                'description': 'What does this recursive function return?',
                'game_type': 'code_snippet',
                'difficulty': 'advanced',
                'question': 'What is the result of factorial(4)?\n\ndef factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n-1)',
                'options': json.dumps(['4', '12', '24']),
                'correct_answer': '24',
                'code_snippet': 'def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n-1)',
                'explanation': 'factorial(4) = 4 * 3 * 2 * 1 = 24. This is the mathematical definition of factorial.',
                'detailed_information': 'Recursion is when a function calls itself. It requires a base case to prevent infinite loops. Recursion is powerful for divide-and-conquer problems like tree traversal and factorial calculations.',
                'reference_links': json.dumps([
                    {'title': 'Recursion Explained', 'url': 'https://www.youtube.com/watch?v=IJDJ0kBx2LM', 'platform': 'YouTube'},
                    {'title': 'Understanding Recursion', 'url': 'https://docs.python.org/3/tutorial/controlflow.html#defining-functions', 'platform': 'Python Docs'}
                ]),
                'points_reward': 20,
                'time_limit': 60,
            },
            {
                'title': 'Lambda Functions',
                'description': 'What does this lambda function do?',
                'game_type': 'code_snippet',
                'difficulty': 'advanced',
                'question': 'What is the result?\n\nfunc = lambda x: x * 2 + 1\nprint(func(5))',
                'options': json.dumps(['10', '11', '12']),
                'correct_answer': '11',
                'code_snippet': 'func = lambda x: x * 2 + 1\nfunc(5)',
                'explanation': 'The lambda function multiplies x by 2 and adds 1. So 5 * 2 + 1 = 11.',
                'detailed_information': 'Lambda functions are anonymous functions in Python. They are useful for short, one-time use functions, especially with map(), filter(), and sort().',
                'reference_links': json.dumps([
                    {'title': 'Lambda Functions in Python', 'url': 'https://www.youtube.com/watch?v=25ovCm9jKfA', 'platform': 'YouTube'},
                    {'title': 'Lambda Documentation', 'url': 'https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions', 'platform': 'Python Docs'}
                ]),
                'points_reward': 20,
                'time_limit': 60,
            },
        ]

        for game_data in games_data:
            Game.objects.get_or_create(
                title=game_data['title'],
                defaults=game_data
            )
            self.stdout.write(self.style.SUCCESS(f"Created game: {game_data['title']}"))
