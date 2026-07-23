import google.generativeai as genai
from engine.gemini_config import GEMINI_API_KEY

print('GEMINI_API_KEY set:', bool(GEMINI_API_KEY))
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    m = genai.GenerativeModel('gemini-2.0-flash')
    try:
        r = m.generate_content('Who is the chief minister of Assam?')
        print('TYPE:', type(r))
        print('TEXT attr:', getattr(r, 'text', None))
        print('RAW:', r)
    except Exception as e:
        print('GENERATE ERROR:', e)
        import traceback; traceback.print_exc()
else:
    print('No API key configured')
