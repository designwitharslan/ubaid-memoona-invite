"""Builds the two invitation pages from the single source page.
Run:  python3 build.py   (source: src/invitation.html)"""
import os, re, pathlib
root=pathlib.Path(__file__).parent
src=(root/'src'/'invitation.html').read_text()
BLANK="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="
# name: (design, note, link-preview image, which evenings)
VAR={'portrait':('e','A line portrait of the couple on ivory','og-portrait.jpg','all'),
     'marble':('d','Marble design, all three evenings','og-three-days-3.jpg','all'),
     'walima':('d','Marble design, Walima only','og-walima-3.jpg','w'),
     'mehndi-walima':('d','Marble design, Mehndi and Walima only (no Barat)','og-mehndi-walima-3.jpg','mw'),
     'wedding':('d','All three evenings, fresh address for sharing','og-three-days-3.jpg','all'),
     'mehndi-and-walima':('d','Mehndi and Walima, fresh address for sharing','og-mehndi-walima-3.jpg','mw'),
     'walima-invitation':('d','Walima only, fresh address for sharing','og-walima-3.jpg','w'),
     'invitation':('d','Same Walima-only page at its older address','og-walima-3.jpg','w')}
def walima_only(h):
    """Leaves only the Walima on the page: card, calendar, clock, headings."""
    def rep(a,b,n=1):
        nonlocal h
        assert h.count(a)==n,(a[:60],h.count(a)); h=h.replace(a,b)
    rep('Mehndi · Barat · Walima</p>','Walima</p>')
    rep('8, 9 &amp; 10 January 2027','Sunday, 10 January 2027')
    rep('      <div><span>Mehndi</span><b>8</b><i>Friday</i></div>\n','')
    rep('      <div><span>Barat</span><b>9</b><i>Saturday</i></div>\n','')
    rep('Three days in January','One evening in January')
    rep('Save <em>the dates</em>','Save <em>the date</em>')
    rep('Tap a wedding day to see its event','Tap the day to see the evening')
    rep('Three <em>celebrations</em>','The <em>Walima</em>')
    rep('  <p class="note">Swipe to see each evening.</p>\n','')
    h,n=re.subn(r'    <article class="ev (mehndi|barat)">.*?</article>\n','',h,flags=re.S); assert n==2
    rep('  <div class="nav">','  <div class="nav" hidden style="display:none">')
    rep('<i class="on"></i><i></i><i></i>','<i class="on"></i>')
    rep('    <button type="button" data-d="0" aria-pressed="false">Mehndi</button>\n','')
    rep('    <button type="button" data-d="1" aria-pressed="false">Barat</button>\n','')
    rep('data-d="2" aria-pressed="true">Walima','data-d="0" aria-pressed="true">Walima')
    rep('<div class="daytabs" id="daytabs"','<div class="daytabs" id="daytabs" hidden style="display:none"')
    rep("ev={8:['Mehndi',0],9:['Barat',1],10:['Walima',2]}","ev={10:['Walima',0]}")
    h,n=re.subn(r"\{n:'Mehndi',.*?\]\]\},\n\s*\{n:'Barat',.*?\]\]\},\n\s*",'',h,flags=re.S); assert n==1
    rep('ma=0,day=2,cur=0','ma=0,day=0,cur=0'); rep('setDay(2,false)','setDay(0,false)'); rep('D[2].m.forEach','D[0].m.forEach')
    h,n=re.subn(r'\n[^\n]*\.ev\.(barat|mehndi)\{[^\n]*','',h); assert n>=3
    rep('.track{perspective:1100px}','.track{perspective:1100px;justify-content:center}')
    return h
def mehndi_walima(h):
    """Takes the Barat out of the page: card, calendar, clock, headings."""
    def rep(a,b,n=1):
        nonlocal h
        assert h.count(a)==n,(a[:60],h.count(a)); h=h.replace(a,b)
    rep('Mehndi · Barat · Walima</p>','Mehndi · Walima</p>')
    rep('8, 9 &amp; 10 January 2027','8 &amp; 10 January 2027')
    rep('      <div><span>Barat</span><b>9</b><i>Saturday</i></div>\n','')
    rep('Three days in January','Two evenings in January')
    rep('Three <em>celebrations</em>','Two <em>celebrations</em>')
    h,n=re.subn(r'    <article class="ev barat">.*?</article>\n','',h,flags=re.S); assert n==1
    rep('<i class="on"></i><i></i><i></i>','<i class="on"></i><i></i>')
    rep('    <button type="button" data-d="1" aria-pressed="false">Barat</button>\n','')
    rep('data-d="2" aria-pressed="true">Walima','data-d="1" aria-pressed="true">Walima')
    rep("ev={8:['Mehndi',0],9:['Barat',1],10:['Walima',2]}","ev={8:['Mehndi',0],10:['Walima',1]}")
    h,n=re.subn(r"         \{n:'Barat',.*?\]\]\},\n",'',h,flags=re.S); assert n==1
    rep('ma=0,day=2,cur=0','ma=0,day=1,cur=0'); rep('setDay(2,false)','setDay(1,false)'); rep('D[2].m.forEach','D[1].m.forEach')
    h,n=re.subn(r'\n[^\n]*\.ev\.barat\{[^\n]*','',h); assert n==2
    return h
def one(h,name):
    f,_,og,days=VAR[name]
    if days=='mw': h=mehndi_walima(h)
    if days=='w': h=walima_only(h)
    a=h.index('/* design: '); b=h.index('/* gold twinkles on the card */')
    h=h[:a]+h[b:]
    h=h.replace('<body class="locked" data-f="e">','<body class="locked" data-f="%s">'%f)
    h=h.replace('<div class="hero" id="hero" data-f="e" data-art="couple-c.webp">','<div class="hero" id="hero" data-f="%s" data-art="couple-c.webp">'%f)
    if name=='portrait': h=h.replace('src="art/hero-d.jpg"','src="%s"'%BLANK)
    else: h=h.replace('src="art/couple-c.webp"','src="%s"'%BLANK)
    h=h.replace('url(art/','url(../art/').replace('src="art/','src="../art/').replace('src="music.mp3"','src="../music.mp3"').replace('src="open.mp3"','src="../open.mp3"')
    title='Ubaid weds Memoona · Wedding Invitation'
    desc='Together with their families, Muhammad Ubaid and Memoona invite you to celebrate their wedding. '+('Walima, Sunday 10 January 2027, Lahore.' if days=='w' else 'Mehndi and Walima, 8 and 10 January 2027, Lahore.' if days=='mw' else 'Mehndi, Barat and Walima, 8 to 10 January 2027, Lahore.')
    head='''<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="noindex">
<meta property="og:type" content="website">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="__SITE__/%s/">
<meta property="og:image" content="__SITE__/%s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#3a0817">
<link rel="icon" type="image/png" href="../favicon.png">'''%(title,desc,title,desc,name,og)
    h=re.sub(r'<title>.*?</title>\n<meta name="claude:search" content="[^"]*">',lambda m:head,h,count=1,flags=re.S)
    assert 'claude:search' not in h and 'VARIANT' not in h
    if days in('mw','w'): assert 'barat' not in h.lower() and 'بارات' not in h
    if days=='w': assert 'mehndi' not in h.lower() and 'مہندی' not in h
    return h
SITE=os.environ.get('SITE_URL','https://designwitharslan.github.io/ubaid-memoona-invite')
for name in VAR:
    (root/name/'index.html').write_text(one(src,name).replace('__SITE__',SITE)); print('built',name)
(root/'index.html').write_text(('''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ubaid weds Memoona · Wedding Invitation</title>
<meta name="robots" content="noindex">
<meta property="og:title" content="Ubaid weds Memoona · Wedding Invitation">
<meta property="og:description" content="Mehndi, Barat and Walima, 8 to 10 January 2027, Lahore.">
<meta property="og:image" content="__SITE__/og-three-days-3.jpg">
<meta http-equiv="refresh" content="0; url=marble/">
<link rel="icon" type="image/png" href="favicon.png">
</head><body style="background:#3a0817;color:#f1dea6;font-family:serif;text-align:center;padding:40px">
<p><a style="color:#f1dea6" href="marble/">Open the invitation</a></p></body></html>
''').replace('__SITE__',SITE))
