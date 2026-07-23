import sys, os
sys.path.insert(0, os.getcwd())
from engine.dual_ai import dual_ai

queries = [
    'open calculator',
    'set volume 10 percent',
    'open ms exel',
    'open youtube through chrome browser',
    'who is Elon Musk',
]

for q in queries:
    print('---', q)
    try:
        mapped = dual_ai.understand_natural_speech(q)
        print('mapped:', mapped)
    except Exception as e:
        print('mapped error:', e)
    try:
        result = dual_ai.execute(q)
        print('result:', result)
    except Exception as e:
        print('execute error:', e)
