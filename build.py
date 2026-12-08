"""Builds the two invitation pages from the single source page.
Run:  python3 build.py   (source: src/invitation.html)"""
import os, re, pathlib
root=pathlib.Path(__file__).parent
src=(root/'src'/'invitation.html').read_text()
BLANK="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="
VAR={'portrait':('e','A line portrait of the couple on ivory','og-portrait.jpg'),
     'marble':('d','A Mughal marble inlay arch','og-marble.jpg')}
def one(h,name):
    f,_,og=VAR[name]
    a=h.index('/* design: portrait by default'); b=h.index('/* gold twinkles on the card */')
    h=h[:a]+h[b:]
    h=h.replace('<body class="locked" data-f="e">','<body class="locked" data-f="%s">'%f)
    h=h.replace('<div class="hero" id="hero" data-f="e" data-art="couple-c.webp">','<div class="hero" id="hero" data-f="%s" data-art="couple-c.webp">'%f)
    if name=='portrait': h=h.replace('src="art/hero-d.jpg"','src="%s"'%BLANK)
    else: h=h.replace('src="art/couple-c.webp"','src="%s"'%BLANK)
    h=h.replace('url(art/','url(../art/').replace('src="art/','src="../art/').replace('src="music.mp3"','src="../music.mp3"').replace('src="open.mp3"','src="../open.mp3"')
    title='Ubaid weds Memoona · Wedding Invitation'
    desc='Together with their families, Muhammad Ubaid and Memoona invite you to celebrate their wedding. Mehndi, Barat and Walima, 8 to 10 January 2027, Lahore.'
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
<meta property="og:image" content="__SITE__/og-portrait.jpg">
<meta http-equiv="refresh" content="0; url=portrait/">
<link rel="icon" type="image/png" href="favicon.png">
</head><body style="background:#3a0817;color:#f1dea6;font-family:serif;text-align:center;padding:40px">
<p><a style="color:#f1dea6" href="portrait/">Open the invitation</a></p></body></html>
''').replace('__SITE__',SITE))
