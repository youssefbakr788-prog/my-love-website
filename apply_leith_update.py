from pathlib import Path
import re, shutil
root=Path(__file__).resolve().parent
p=root/'index.html'
if not p.exists():
    raise SystemExit('ضع ملف apply_leith_update.py بجانب index.html وملفات الموقع ثم شغله.')
html=p.read_text(encoding='utf-8')
if 'leith-clean.js' in html:
    raise SystemExit('التحديث مركّب بالفعل. لم يتم تعديل أي ملف.')
shutil.copy2(p,root/'index.before-clean-update.html')
removed=['leith-ai','briefing','vision','memory','library','faith','habits']
for name in removed:
    html=re.sub(r'<a\b(?=[^>]*data-route="'+name+r'")[^>]*>[\s\S]*?</a>','',html)
html=html.replace('data-route="ceo" href="#ceo"><span class="nav-icon">⌂</span><span>المقر التنفيذي</span>', 'data-route="ceo" href="#ceo"><span class="nav-icon">⌂</span><span>📊 الداشبورد</span>')
html=html.replace('<h2>مركز العمليات · To-Do</h2>','<h2>المهام · الدين · العادات</h2>')
html=html.replace('خطط يومك من مكان واحد. كل مهمة لها إدارة وأولوية وتاريخ؛ المهام المنجزة لا تُحذف من السجل.','خطط يومك من مكان واحد: مهامك، صلواتك، أذكارك وعاداتك. كل حاجة بتتحفظ بنفس سجلاتك الحالية.')
html=html.replace('<div class="two-col"><div class="panel"><h3>إضافة مهمة جديدة</h3>','<div class="leith-task-jump"><a href="#task-core">☑ المهام</a><a href="#task-faith">☪ الدين والأذكار</a><a href="#task-habits">✓ العادات</a></div><div id="task-core" class="two-col"><div class="panel"><h3>إضافة مهمة جديدة</h3>')
html=html.replace('<div class="ceo-command" id="ceoCommand">','<div class="leith-dashboard-banner"><div><span class="eyebrow">LEITH / PERSONAL COMMAND CENTER</span><h2>📊 داشبورد حياتك</h2><p>المهام والأهداف والصحة والفلوس والوقت — كل شيء في مكان واحد، من بياناتك الفعلية.</p></div><a class="primary" href="#tasks">افتح مهام اليوم ↗</a></div><div class="ceo-command" id="ceoCommand">')
html=re.sub(r'href="#(?:leith-ai|briefing|vision|memory|library|faith|habits)"','href="#tasks"',html)
if '<script src="v4.js" defer></script>' in html:
    html=html.replace('<script src="v4.js" defer></script>','<script src="v4.js" defer></script><link rel="stylesheet" href="leith-clean.css"><script src="leith-clean.js" defer></script>')
else:
    html=html.replace('</body>','<link rel="stylesheet" href="leith-clean.css"><script src="leith-clean.js" defer></script></body>')
p.write_text(html,encoding='utf-8')
print('تم تحديث index.html وحفظ نسخة احتياطية index.before-clean-update.html')
