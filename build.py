"""Build parallel English and Arabic routes from the project inventory and CV."""
import json,os
from pathlib import Path
from html import escape
D=Path('dist')
ORIGIN='https://ashrafgi.space'
sizes=json.loads(Path('image-sizes.json').read_text())

def image_tag(file, alt='', preview=False):
 width,height=sizes[file]
 sources=''
 thumb=str(Path(file).with_name('thumb.webp'))
 if preview and thumb in sizes and sizes[thumb][0]<width:
  sources=f' srcset="/{thumb} {sizes[thumb][0]}w, /{file} {width}w" sizes="(max-width: 600px) 90vw, 45vw"'
 return f'<img loading="lazy" decoding="async" src="/{file}" width="{width}" height="{height}"{sources} alt="{alt}">'

archive=json.loads(Path('archive.json').read_text())
major=json.loads(Path('major.json').read_text())
career=json.loads(Path('career.json').read_text())
categories=[('Educational publishing','النشر التعليمي'),('Books & magazines','الكتب والمجلات'),('Brand identity','الهويات البصرية'),('Corporate design','المطبوعات المؤسسية'),('Digital content & motion','المحتوى الرقمي والموشن')]
archive_categories=[2,2,2,2,2,3,3,3,2,2,2,2,4,2,2,2,1,1,1,1,1,1,1,1,4,4,4,4,4,4,4,4]
ar_titles=['عسل امتياز','بناية للمقاولات','تغليف قهوة كوباكابانا','أسواق الذاكر','هوية إم سي ميديا','بطاقات أورو ماكينا','كتالوج خِند ماليزيا','الملف التعريفي لشركة MEBC','شعار وختم الفتح','شعار موقع متكلم','الهندسية للصيانة والمقاولات المتخصصة','صندوق الزكاة الاستثماري','حملة كتاب النواخذة','شعار فريق أوتيس للروبوتات','شعار وختم برايت فيوتشر','أرابكس للتصدير والاستيراد','كتاب النواخذة','إخراج مجلة المعلوماتية','كتاب نحو عالم بلا خوف']+['إخراج مقال']*5+['الحلويات التركية','مجوهرات الينبوع','محتوى ألفابت على إنستغرام','محتوى ماراغو على إنستغرام','منشورات خِند','حساب بيكرو على إنستغرام','صور مصغّرة ليوتيوب','قهوة شربتلي']
ar_major=['سلسلة نبراس التعليمية','سلسلة التكلّم للأطفال','مرسوم / بيت مرسوم','مجلة حراء','ثوابت فيجن','مركز إبداع للدراسات']
ar_scope=['قدت تصميم الصفحات الداخلية لستة كتب طلاب وستة أدلة معلمين، ضمن سلسلة طُوّرت لجامعة الأميرة نورة بنت عبد الرحمن. شمل دوري بناء النظام الطباعي والإشراف على الرسامين ومراجعة جودة الإنتاج. تولّى فريق آخر تصميم الأغلفة.','أتولى في دار بروج التنفيذ البصري لثلاثة من المستويات الأربعة لسلسلة التكلّم للأطفال. أجمع بين القصص والأنشطة والشخصيات والرسوم لتقديم العربية بما يناسب عمر المتعلم.','شاركت في تأسيس مرسوم وطوّرت هويتها ومنتجاتها وحضورها الرقمي. صمّمت أكثر من ٥٠ تابلوه مستوحى من الفن العربي والذكريات، وساهمت في إنتاج وبيع أكثر من ٤٠٠ تابلوه في السنة الأولى للتشغيل الرسمي.','شاركت في إخراج المقالات والأغلفة والصفحات الداخلية للطبعة العربية، وتولّيت تصميم محتوى المجلة على المنصات الاجتماعية. يستمر تعاوني في مشروعات مختارة تشمل الفيديو القصير.','تعاونت مع فريق المجموعة في البحرين عن بُعد من ٢٠٢١ إلى يونيو ٢٠٢٦. صمّمت مطبوعات تعريفية وبروشورات ومواد رقمية تراعي هوية كل شركة.','تولّيت التصميم البصري للمركز من ٢٠١٩ إلى ٢٠٢٢. ترجمت الموضوعات الثقافية والبحثية إلى منشورات رقمية، وحرّرت مقاطع قصيرة للصوت والصورة.']
major_categories=[0,0,2,1,3,4]
routes=[]
def render(ar):
 def t(en,arabic):return arabic if ar else en
 prefix='/ar' if ar else ''
 def link(route):return prefix+'/'+route.strip('/')+('/' if route.strip('/') else '')
 cv='/Mohamed_Ashraf_CV.pdf'
 email='mohammed.ashraf.dr@gmail.com'
 def contacts():
  return f'<p>{t("Nasr City, Cairo, Egypt","مدينة نصر، القاهرة، مصر")}</p><a dir="ltr" href="mailto:{email}">{email}</a><a dir="ltr" href="tel:+201024414084">+20 102 441 4084</a><a href="https://www.linkedin.com/in/ashrafgi/">LinkedIn · ashrafgi</a><a href="https://ashrafgi.myportfolio.com/home">Adobe Portfolio</a><a download href="{cv}">{t("Download CV","تحميل السيرة الذاتية")} · PDF</a>'
 def contact_panel():
  actions=[("whatsapp","https://wa.me/201024414084",t("WhatsApp","واتساب")),("phone","tel:+201024414084","+20 102 441 4084"),("linkedin","https://www.linkedin.com/in/ashrafgi/","LinkedIn")]
  buttons=''.join(f'<a href="{url}"><img alt="" src="/icons/{icon}.svg"><span dir="auto">{label}</span></a>' for icon,url,label in actions)
  return f'<div class="contactActions">{buttons}</div><a class="cta" download href="{cv}">{t("Download CV","تحميل السيرة الذاتية")}</a>'
 def page(route,title,body):
  if route=='about':
   programs=[('photoshop','Photoshop'),('illustrator','Illustrator'),('indesign','InDesign'),('claude','Claude'),('chatgpt','ChatGPT'),('premierepro','Premiere Pro'),('audition','Audition'),('elevenlabs','ElevenLabs'),('suno','Suno')]
   icons=''.join(f'<li><img src="/tools/{key}.svg" alt=""><span>{name}</span></li>' for key,name in programs)
   body+=f'<section class="section"><h2>{t("Studio tools","أدوات العمل")}</h2><ul class="toolGrid">{icons}</ul></section>'
  if route=='':
   products=[
    (t("Bayt Marsoum","بيت مرسوم"),t("Arabic art for the home, told through framed words and memories.","تابلوهات للبيت تجمع بين فن الحروف العربية والذكريات."),link("projects/marsoum"),t("Explore the brand","اكتشف مرسوم")),
    (t("Zakher","زاخر"),t("An upcoming app.","تطبيق قادم."),None,None)]
   entries=''
   for name,description,url,label in products:
    action=f'<a class="link" href="{url}">{label}</a>' if url else ''
    store=f'<a class="cta" href="https://www.marsoumgallery.com/">{t("Visit store","زر المتجر")}</a>' if url else ''
    period=f'<small>{t("2025 – present","٢٠٢٥ – الآن")}</small>' if url else ''
    entries+=f'<article><div class="productTitle"><h3>{name}</h3>{store}</div>{period}<p>{description}</p>{action}</article>'
   body+=f'<section id="products" class="section products"><h2>{t("My products","منتجاتي")}</h2><div>{entries}</div></section>'
  switch=('/' if ar else '/ar/')+route.strip('/')+('/' if route else '')
  nav=''.join(f'<a href="{link(p)}">{t(en,a)}</a>' for p,en,a in [('work','Work','الأعمال'),('about','About','نبذة عنّي')])
  nav+=f'<a href="{link("")}#products">{t("My products","منتجاتي")}</a>'
  contact=t('Contact','تواصل معي')
  brand='<span dir="ltr">ashrafgi</span>'
  d=D/link(route).strip('/');d.mkdir(parents=True,exist_ok=True);routes.append(link(route))
  canonical=ORIGIN+link(route)
  english=ORIGIN+'/'+(route.strip('/')+'/' if route else '')
  arabic=ORIGIN+'/ar/'+(route.strip('/')+'/' if route else '')
  description=title+' · '+t("Mohamed Ashraf, Senior Brand & Editorial Designer","محمد أشرف، مصمم أول للهويات والمطبوعات")
  share=ORIGIN+'/social.jpg'
  if route.startswith('archive/'):
   project=next(item for item in archive if route=='archive/'+item['slug'])
   share=ORIGIN+'/'+project['assets'][0]['file']
  seo=f'<link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="en" href="{english}"><link rel="alternate" hreflang="ar" href="{arabic}"><link rel="alternate" hreflang="x-default" href="{english}"><meta property="og:type" content="website"><meta property="og:locale" content="{t("en_US","ar_EG")}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{share}"><meta property="og:description" content="{description}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{share}">'
  (d/'index.html').write_text(f'''<!doctype html><html lang="{t("en","ar")}" dir="{t("ltr","rtl")}"><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>{title} | ashrafgi</title><meta name="description" content="{title} · {t("Mohamed Ashraf, Senior Brand & Editorial Designer","محمد أشرف، مصمم أول للهويات والمطبوعات")}"><meta property="og:title" content="{title} | ashrafgi"><link rel="icon" href="/favicon.ico?v=ashrafgi"><link rel="stylesheet" href="/depth.css"><script defer src="/depth.js"></script>{seo}<link rel="stylesheet" href="/fonts.css"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/studio.css"><script defer src="/site.js"></script><script defer src="/studio.js"></script><script defer src="/details.js"></script><link rel="stylesheet" href="/details.css"></head><body class="{('landing' if not route else '')}"><a class="skip" href="#main">{t("Skip to content","انتقل للمحتوى")}</a><header><a class="word" href="{link("")}">{brand}</a><img class="centerMark mark" src="/mark.png" alt=""><nav>{nav}<a class="switch" href="{switch}" lang="{t("ar","en")}">{t("العربية","English")}</a><span class="contactSlot"><a class="consult" href="https://wa.me/201024414084">{t("Consultations","للاستشارات")}</a><button class="contactBtn">{contact}</button></span></nav></header><main id="main">{body}</main><footer><img class="footmark" src="/mark.png" alt=""><h2>{t("Let’s make something","لنصمّم شيئًا")} <span class="closingWord">{t("meaningful.","له معنى.")}</span></h2><a href="{link("contact")}">{contact}</a><a download href="{cv}">{t("Download CV","تحميل السيرة الذاتية")}</a></footer><dialog class="contactBox" aria-labelledby="contactHeading"><button data-dismiss>{t("Close","إغلاق")}</button><h2 id="contactHeading">{contact}</h2><p>{t("Mohamed Ashraf","محمد أشرف")}</p>{contact_panel()}</dialog></body></html>''')
 def cat(i):return t(*categories[i])
 def title(i):return t(archive[i]['title'],ar_titles[i])
 def display(route,name,category,image=None,idx=0):
  vis=image_tag(image,preview=True) if image else f'<div class="folioPlate"><img src="/mark.png" alt=""><span>{escape(name)}</span></div>'
  return f'<a class="card" data-kind="{category}" href="{link(route)}">{vis}<h3>{escape(name)}</h3><small>{cat(category)}</small></a>'
 cards=[display('projects/'+m[0],t(m[1],ar_major[i]),major_categories[i]) for i,m in enumerate(major)]+[display('archive/'+p['slug'],title(i),archive_categories[i],p['assets'][0]['file']) for i,p in enumerate(archive)]
 def note():return f'<div class="noteAnchor"><aside class="notepaper"><small>{t("From my sketchbook","من دفتري")}</small><p>{t("In a crowd of images, meaning goes missing.","في زحامِ الصورِ يُفتقدُ المعنى.")}</p><b dir="ltr">ashrafgi</b></aside></div>'
 hero=f'<section class="hero graph"><div><span class="meta kicker">{t("Mohamed Ashraf","محمد أشرف")}</span><h1>{t("Design with purpose.<br><em>Create with meaning.</em>","أصمّم لهدف.<br><em>وأبتكر لمعنى.</em>")}</h1><p><strong>{t("Senior Brand & Editorial Designer","مصمم أول للهويات البصرية والمطبوعات")}</strong></p><p>{t("I build visual identities and editorial experiences shaped by Arabic culture and storytelling.","أصمّم هويات بصرية وتجارب قراءة تستمدّ لغتها من الثقافة العربية وفنّ الحكي.")}</p><div class="actions"><a class="cta" href="{link("work")}">{t("Explore my work","اكتشف أعمالي")}</a><a class="link" download href="{cv}">{t("Download CV","تحميل السيرة الذاتية")}</a></div></div>{note()}</section>'
 slides=''.join(f'<article class="milestone" data-step="{i}"><strong>{row[0]}</strong><h3>{t(row[1],row[2])}</h3><b>{t(row[3],row[4])}</b><p>{t(row[5],row[6])}</p></article>' for i,row in enumerate(career))
 timeline=f'<section class="timeline"><div class="sparks" aria-hidden="true">'+''.join(f'<i style="left:{i*19%99}%;top:{i*31%94}%;animation-delay:-{i}s"></i>' for i in range(24))+f'</div><h2>{t("Career timeline","مسيرتي المهنية")}</h2><div class="rail" tabindex="0" aria-label="{t("Career timeline","المسار الزمني")}">{slides}</div><div class="railbuttons"><button data-back>{t("Previous","السابق")}</button><output aria-live="polite"></output><button data-forward>{t("Next","التالي")}</button></div></section>'
 years=json.loads(Path('archive-years.json').read_text())
 def poster(i,selected=False):
  item=archive[i];year=years.get(item['title'],'')
  caption=cat(archive_categories[i])+' · '+year if selected else year
  return f'<a href="{link("archive/"+item["slug"])}">{image_tag(item["assets"][0]["file"],preview=True)}<span>{escape(title(i))}</span><small>{caption}</small></a>'
 tiles=''.join(poster(i) for i in [16,0,8,17,2,13,12,5,6,1,24,18])
 strip=f'<section class="archiveShow"><h2>{t("From the archive","من أرشيف أعمالي")}</h2><div class="archiveTrack" tabindex="0" aria-label="{t("Project carousel","سلايدر الأعمال")}">{tiles}</div><div class="archiveControls"><button data-earlier>{t("Previous","السابق")}</button><output aria-live="polite"></output><button data-later>{t("Next","التالي")}</button></div></section>'
 people=json.loads(Path('partners.json').read_text())
 marks=[]
 for key,en,arabic,country,balad in people:
  name=t(en,arabic);asset='partners/'+key+'.png'
  logo=f'<img loading="lazy" src="/{asset}" alt="">' if (D/asset).exists() else f'<span class="nameMark">{name}</span>'
  marks.append(f'<li data-partner="{key}"><div class="partnerLogo">{logo}</div><strong>{name}</strong><small>{t(country,balad)}</small></li>')
 sparkles='<div class="sparks" aria-hidden="true">'+''.join(f'<i style="left:{(i*17)%98}%;top:{(i*23)%97}%;animation-delay:-{i}s"></i>' for i in range(24))+'</div>'
 partners=f'<section class="partners section">{sparkles}<h2>{t("Organisations I’ve worked with","جهات تعاونت معها")}</h2><ul class="partnerRail" tabindex="0" aria-label="{t("Organisations","الجهات")}">{"".join(marks)}</ul></section>'
 picks=''.join(poster(i,True) for i in [0,2,6,12,16,17])
 page('',t('Mohamed Ashraf','محمد أشرف'),hero+timeline+strip+partners+f'<section id="selected" class="section"><div class="row"><h2>{t("Selected projects","مشروعات مختارة")}</h2><a class="link" href="{link("work")}">{t("All projects","كل الأعمال")}</a></div><div class="picks">{picks}</div></section>')
 opts=''.join(f'<option value="{i}">{cat(i)}</option>' for i in range(len(categories)))
 page('work',t('Project gallery','معرض الأعمال'),f'<section class="section"><h1>{t("Project gallery.","معرض الأعمال.")}</h1><div class="controls"><label>{t("Field","المجال")} <select id="kind"><option value="">{t("All fields","كل المجالات")}</option>{opts}</select></label></div><p class="result" aria-live="polite"></p><div class="grid">{"".join(cards)}</div></section>')
 for i,m in enumerate(major):
  name=t(m[1],ar_major[i]);n=major[(i+1)%len(major)]
  periods=[("Part-time design lead, 2021–2024, with design support through 2025.","قيادة التصميم بدوام جزئي من ٢٠٢١ إلى ٢٠٢٤، ثم دعم التصميم حتى ٢٠٢٥."),("Senior designer at Bruj Books since 2022.","مصمم أول لدى بروج للنشر منذ ٢٠٢٢."),("Co-founder and brand designer since 2025.","شريك مؤسس ومصمم الهوية منذ ٢٠٢٥."),("Editorial team, 2016–2021, with selected collaborations since.","ضمن فريق التحرير والتصميم من ٢٠١٦ إلى ٢٠٢١، ثم تعاون في مشروعات مختارة."),("Part-time remote designer, 2021–June 2026.","مصمم بدوام جزئي عن بُعد من ٢٠٢١ إلى يونيو ٢٠٢٦."),("In-house graphic designer, 2019–2022.","مصمم جرافيك ضمن فريق المركز من ٢٠١٩ إلى ٢٠٢٢.")]
  social=f'<p class="copy"><a class="link" href="https://www.instagram.com/baytmarsoum/">{t("Bayt Marsoum on Instagram","بيت مرسوم على إنستجرام")}</a></p>' if m[0]=="marsoum" else ''
  page('projects/'+m[0],name,f'<section class="section case"><a class="link" href="{link("work")}">{t("Work index","معرض الأعمال")}</a><h1>{name}</h1><b>{cat(major_categories[i])}</b><p class="copy">{t(*periods[i])} {t(m[6],ar_scope[i])}</p>{social}<a class="link" href="{link("projects/"+n[0])}">{t("Next project","المشروع التالي")}</a></section>')
 for i,p in enumerate(archive):
  name=title(i)
  gallery=''.join(image_tag(a["file"],escape(name)+" · "+str(j+1)) for j,a in enumerate(p['assets']))
  year=years.get(p['title'])
  summary=t(f"{name} is a {cat(archive_categories[i]).lower()} project",f"«{name}» مشروع في مجال {cat(archive_categories[i])}")+(t(f" from {year}.",f" من عام {year}.") if year else ".")
  source=f'<a class="link" href="{p["url"]}">{t("Original gallery","المعرض الأصلي")}</a>' if p.get('original_gallery_available',True) else ''
  page('archive/'+p['slug'],escape(name),f'<section class="section"><a class="link" href="{link("work")}">{t("Work index","معرض الأعمال")}</a><h1>{escape(name)}</h1><p class="copy">{escape(summary)}</p><div class="stackGallery">{gallery}</div>{source}</section>')
 page('about',t('About Mohamed','عن محمد'),f'<section class="hero graph"><div><h1>{t("Mohamed Ashraf","محمد أشرف")}</h1><p>{t("I bring more than ten years of design experience to educational publishing, identity and Arabic visual communication. My engineering background informs how I organise a page and build a visual system.","أعمل في التصميم منذ أكثر من عشر سنوات، بين النشر التعليمي والهويات البصرية والتواصل البصري بالعربية. تساعدني خلفيتي الهندسية في تنظيم الصفحة وبناء نظام بصري متماسك.")}</p><a class="link" download href="{cv}">{t("Download CV","تحميل السيرة الذاتية")}</a></div>{note()}</section>'+timeline)
 page('contact',t('Contact','التواصل'),f'<section class="section contacts"><h1>{t("Get in touch.","تواصل معي.")}</h1>{contacts()}</section>')
for ar in [False,True]:render(ar)

(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{ORIGIN}{route}</loc></url>\n' for route in routes)+'</urlset>\n')
(D/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n')
