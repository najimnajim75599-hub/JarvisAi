import sys, os
# Ensure workspace root is on sys.path
sys.path.insert(0, os.path.abspath(os.getcwd()))

from engine.gemini_config import GEMINI_API_KEY
import google.generativeai as genai

print('GEMINI_KEY_PRESENT:', bool(GEMINI_API_KEY))

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    m = genai.GenerativeModel('gemini-2.0-flash')
    try:
        r = m.generate_content('Who is the chief minister of Assam?')
        print('RESPONSE_ATTRS:', [a for a in dir(r) if not a.startswith('_')])
        print('RESPONSE_TEXT:', getattr(r, 'text', None))
    except Exception as e:
        print('GENERATE_EXCEPTION:', e)
        import traceback; traceback.print_exc()
else:
    print('NO_KEY')
