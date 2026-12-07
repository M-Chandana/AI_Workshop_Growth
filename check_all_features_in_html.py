import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== COMPLETE FUNCTION AUDIT ===")

funcs = [
    'switchLang',
    'Backend',
    'notifyWhatsApp',
    'renderLeaderboards',
    'drawProjectCard',
    'openVerifyModal',
    'openCertModal',
    'openSubmitProjModal',
    'genIdea',
    'updateBreakoutRooms',
    'triggerWhatsAppReminder',
    'rateLimiter'
]

for func in funcs:
    found = func in html
    print(f"Function/Object '{func}': {'EXISTS' if found else 'MISSING'}")

