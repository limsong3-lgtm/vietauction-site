"""Echoes of Time III (Dec 2026): the home hero shows the EOT3 medallion (replacing the EOT2 cover) and links to
early registration; "Hanoi" is dropped so the next auction reads March 2027 only; the registration form returns
as early registration for Echoes of Time III.
Run once from the repo root: python3 tools/apply_eot3_early_reg.py && python3 tools/build_eot2_page.py"""
import re, sys, subprocess
p = 'index.html'
s = open(p, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:90]!r}')
    s = s.replace(old, new)

# ---- meta (EN/VI/KO)
rep('Our next auction of Vietnamese and Chinese antique ceramics will be in Hanoi in March 2027.',
    'Our next auction, Echoes of Time III, will be in March 2027. Early registration is open.', 2)
rep('<meta property="og:title" content="VietAuction · Next auction in Hanoi, March 2027">',
    '<meta property="og:title" content="VietAuction · Echoes of Time III, March 2027 · Register early">')
rep('Our next auction will be in Hanoi in March 2027, details coming soon.',
    'Our next auction, Echoes of Time III, will be in March 2027. Early registration is open.')
rep('베트남·중국 고도자기 다음 경매는 2027년 3월 하노이에서 열립니다.',
    '다음 경매 Echoes of Time III는 2027년 3월에 열립니다. 사전 등록을 받고 있습니다.')
rep('Phiên đấu giá gốm sứ cổ Việt Nam và Trung Hoa tiếp theo sẽ diễn ra tại Hà Nội vào tháng 3 năm 2027.',
    'Phiên đấu giá tiếp theo, Echoes of Time III, sẽ diễn ra vào tháng 3 năm 2027. Đã mở đăng ký sớm.')

# ---- header button
rep('<a class="cta sm" href="#contact" data-contact-link>Hanoi · March 2027</a>',
    '<a class="cta sm" href="#register">Register early</a>')

# ---- hero: EOT2 cover -> EOT3 medallion linking to early registration
rep('''<a class="eot-cover" href="echoes-of-time-2.html">
    <img src="img/eot2/cover.jpg" alt="Echoes of Time II catalogue cover" width="900" height="1275" decoding="async">
    <span class="eot-cap"><span>Echoes of Time II · 21 November 2026</span><b>See the lots</b></span>
  </a>''', '''<a class="eot3" href="#register">
    <img src="img/eot3/medallion-plate.webp" alt="Echoes of Time III emblem" width="960" height="960" decoding="async">
    <span class="eot3-cap"><span>Echoes of Time III · March 2027</span><b>Register early</b></span>
  </a>''')
rep('.eot-cover img{display:block;width:100%;height:auto}',
    '.eot-cover img{display:block;width:100%;height:auto}\n'
    '.eot3{display:flex;flex-direction:column;align-items:center;gap:22px;justify-self:center;width:100%;max-width:460px;text-decoration:none;color:var(--fg)}\n'
    '.eot3 img{display:block;width:100%;height:auto;border-radius:50%;filter:drop-shadow(0 18px 30px rgba(20,30,60,.22));transition:transform .4s}\n'
    '.eot3:hover img{transform:translateY(-3px) rotate(-3deg)}\n'
    '.eot3-cap{display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}\n'
    '.eot3-cap span{font-size:.78rem;letter-spacing:.18em;text-transform:uppercase;color:var(--bronze)}\n'
    '.eot3-cap b{font-weight:600;font-size:.85rem;text-transform:uppercase;letter-spacing:.1em;color:var(--on-cobalt);background:var(--cobalt);padding:12px 26px}\n'
    '.eot3:hover .eot3-cap b{opacity:.9}\n'
    '@media (prefers-reduced-motion:reduce){.eot3 img{transition:none}.eot3:hover img{transform:none}}')

# ---- next-auction band: no Hanoi, link to early registration
rep('''  <div class="l"><div class="lab">Next auction</div><div class="nm">Hanoi · March 2027</div></div>
  <dl><dt>Date</dt><dd>March 2027</dd><dt>Venue</dt><dd>Hanoi</dd></dl>
  <a class="cta" href="#contact" data-contact-link>Hear about it first</a>''',
'''  <div class="l"><div class="lab">Next auction</div><div class="nm">Echoes of Time III · March 2027</div></div>
  <dl><dt>Date</dt><dd>March 2027</dd></dl>
  <a class="cta" href="#register">Register early</a>''')
rep("  if(dds[1])dds[1].textContent=L2('Hanoi, venue coming soon','Hà Nội, địa điểm sẽ sớm được công bố','하노이, 장소는 곧 안내 예정');\n", '')

# ---- registration section: closed notice -> early registration form (form restored from before the post-auction update)
old = subprocess.run(['git', 'show', 'b41eba3:index.html'], capture_output=True, text=True, check=True).stdout
m = re.search(r'<section id="register">.*?</section>', old, re.S)
form = m.group(0)
def frep(a, b):
    global form
    if form.count(a) != 1: sys.exit(f'form: {a[:60]!r}')
    form = form.replace(a, b)
frep('<div class="eyebrow">Bid with us</div>', '<div class="eyebrow">Early registration</div>')
frep('<h2>Register to bid in Echoes of Time 2</h2>', '<h2>Register early for Echoes of Time III</h2>')
frep('<p>Registering is free and takes a minute. We use these details to reach you about this auction, and we never publish them.</p>',
     '<p>Our next auction will be held in March 2027. Register now and our team will contact you as soon as the date and lots are announced. Registering is free and we never publish your details.</p>')
frep('<p>Our team will contact you on the number you gave. Keep an eye out for a message about Echoes of Time 2.</p>',
     '<p>Our team will contact you on the number you gave as soon as the date and lots for Echoes of Time III are announced.</p>')
frep('<button class="cta" type="submit">Register to bid</button>', '<button class="cta" type="submit">Register early</button>')
s, n = re.subn(r'<section id="register">.*?</section>', lambda _: form, s, count=1, flags=re.S)
if n != 1: sys.exit('register section not found')

m = re.search(r"\n/\* registration \*/\n\$\('rf'\)\.addEventListener.*?\nif\(REG_ENDPOINT\)\$\('demo'\)\.hidden=true;\n", old, re.S)
js = m.group(0)
for a, b in [("auction:'Echoes of Time 2'", "auction:'Echoes of Time III · March 2027 (early registration)'"),
             ("btn.textContent=L2('Register to bid','Đăng ký đấu giá','응찰 등록')", "btn.textContent=L2('Register early','Đăng ký sớm','사전 등록')")]:
    if js.count(a) != 1: sys.exit(f'js: {a!r}')
    js = js.replace(a, b)
rep('paintContact();document.addEventListener(\'va-lang\',paintContact);\n',
    'paintContact();document.addEventListener(\'va-lang\',paintContact);\n' + js.lstrip('\n'))

# ---- translations for the new strings
VI = {"Register early": "Đăng ký sớm", "Early registration": "Đăng ký sớm",
      "Echoes of Time III · March 2027": "Echoes of Time III · Tháng 3 năm 2027",
      "Echoes of Time III emblem": "Biểu tượng Echoes of Time III",
      "Register early for Echoes of Time III": "Đăng ký sớm cho Echoes of Time III",
      "Our next auction will be held in March 2027. Register now and our team will contact you as soon as the date and lots are announced. Registering is free and we never publish your details.":
      "Phiên đấu giá tiếp theo của chúng tôi sẽ diễn ra vào tháng 3 năm 2027. Hãy đăng ký ngay, đội ngũ của chúng tôi sẽ liên hệ với bạn ngay khi ngày tổ chức và danh sách các lô được công bố. Đăng ký hoàn toàn miễn phí và chúng tôi không bao giờ công khai thông tin của bạn.",
      "Our team will contact you on the number you gave as soon as the date and lots for Echoes of Time III are announced.":
      "Đội ngũ của chúng tôi sẽ liên hệ qua số bạn đã cung cấp ngay khi ngày tổ chức và danh sách các lô của Echoes of Time III được công bố."}
KO = {"Register early": "사전 등록", "Early registration": "사전 등록",
      "Echoes of Time III · March 2027": "Echoes of Time III · 2027년 3월",
      "Echoes of Time III emblem": "Echoes of Time III 엠블럼",
      "Register early for Echoes of Time III": "Echoes of Time III 사전 등록",
      "Our next auction will be held in March 2027. Register now and our team will contact you as soon as the date and lots are announced. Registering is free and we never publish your details.":
      "다음 경매는 2027년 3월에 열립니다. 지금 등록하시면 일정과 출품작이 발표되는 대로 저희 팀이 연락드리겠습니다. 등록은 무료이며 개인 정보는 절대 공개하지 않습니다.",
      "Our team will contact you on the number you gave as soon as the date and lots for Echoes of Time III are announced.":
      "Echoes of Time III의 일정과 출품작이 발표되는 대로 남겨 주신 번호로 저희 팀이 연락드리겠습니다."}
import json
add = ('/* ---- Echoes of Time III (Dec 2026): medallion hero, early registration, March 2027 without venue ---- */\n'
       f'Object.assign(VI,{json.dumps(VI, ensure_ascii=False)});\n'
       f'Object.assign(KO,{json.dumps(KO, ensure_ascii=False)});\n')
rep('\n/* mobile menu */\n', '\n' + add + '\n/* mobile menu */\n')

open(p, 'w', encoding='utf-8').write(s)
print('updated index.html')
