# Gallery and blog pages. Run from build.py (exec'd in its namespace, so page(), page_hero(), ic() etc. are available).
import datetime as _dt

GALLERY_PHOTOS = [(f'{IMG}2026/03/{f}.jpg', c) for c, files in [
    ('Fridge', ['Fridge-Repair-1', 'Fridge-Repair-2', 'Fridge-Repair-3', 'Fridge-Repair-4']),
    ('Freezer', ['Freezer-Repair-1', 'Freezer-Repair-2', 'Freezer-Repair-3', 'Freezer-Repair-4']),
    ('Washing Machine', ['Washing-Machine-Repairs-1', 'Washing-Machine-Repairs-2', 'Washing-Machine-Repairs-3', 'Washing-Machine-Repairs-4']),
    ('Dryer', ['Dryer-Repair-1', 'Dryer-Repair-2', 'Dryer-Repair-3', 'Dryer-Repair-4']),
    ('Dishwasher', ['Dishwasher-Repairs-1', 'Dishwasher-Repairs-2', 'Dishwasher-Repairs-3', 'Dishwasher-Repairs-4']),
    ('Oven', ['Oven-Repair-1', 'Oven-Repair-2', 'Oven-Repair-3', 'Oven-Repair-4'])] for f in files] + [
    (IMG + '2025/08/washing-machine-repairs-mobile.webp', 'Washing Machine'), (IMG + '2025/08/service-1.jpg', 'Dishwasher'),
    (IMG + '2025/08/oven-repair.jpg', 'Oven'), (IMG + '2025/08/fridge-repair51.webp', 'Freezer'), (IMG + '2025/08/service-3.jpg', 'Fridge'),
    (IMG + '2025/08/marchwood_washingmachine.jpg', 'Washing Machine'), (IMG + '2025/08/washing-machine-repair-Fyshwick.webp', 'Washing Machine')]

BLOG_POSTS = [
 {
  "slug": "appliance-repairs-near-me",
  "date": "2025-12-20",
  "title": "Appliance Repairs Near Me — Fast Service in Canberra",
  "img": "https://fyshwickappliancesrepair.com.au/wp-content/uploads/2025/08/Appliance-Repairs-Near-Me.avif",
  "excerpt": "When your washing machine stops spinning or your fridge starts making strange noises, the first thing most people do is search for “appliance repairs near",
  "body": "<p>When your washing machine stops spinning or your fridge starts making strange noises, the first thing most people do is search for “appliance repairs near me.” The good news? If you’re in Canberra or surrounding areas like Fyshwick, help is closer than you think.</p>\n<h2>Why Search for Appliance Repairs Near Me?</h2>\n<p>Local appliance repair services mean faster response times, less waiting around, and technicians who know the common issues with appliances in your area. Whether it’s a dishwasher that won’t drain or an oven that won’t heat, a nearby expert can usually fix it quicker than a large service chain.</p>\n<h2>Appliances We Repair</h2>\n<p>Our skilled team provides mobile repairs for:</p>\n<ol><li>Washing machines (not draining, not spinning, leaking)</li><li>Dryers (no heat, won’t turn on, noisy operation)</li><li>Ovens &amp; stoves (not heating, broken elements)</li><li>Fridges &amp; freezers (not cooling, over-freezing, strange noises)</li><li>Dishwashers (water not draining, bad smells, error codes)</li></ol>\n<h2>Mobile Repairs at Your Doorstep</h2>\n<p>Instead of hauling a heavy fridge or dryer to a workshop, our technicians come directly to your doorstep. With fully equipped vans, we diagnose and repair most issues on-site. This saves you time, money, and hassle.</p>\n<h3>Serving Fyshwick &amp; Canberra-Wide</h3>\n<p>Whether you’re in Fyshwick, Gungahlin, Tuggeranong, or anywhere in Canberra, our mobile appliance repair service has you covered. A quick search for “appliance repairs near me” connects you with fast, reliable experts who get the job done right the first time.</p>"
 },
 {
  "slug": "affordable-appliance-repair-service-in-canberra",
  "date": "2025-12-15",
  "title": "Affordable Appliance Repair Service in Canberra",
  "img": "https://fyshwickappliancesrepair.com.au/wp-content/uploads/2025/08/service-3.jpg",
  "excerpt": "If your washing machine stops spinning or your oven refuses to heat, finding the right appliance repair service in Canberra can save you time, money,",
  "body": "<p>If your washing machine stops spinning or your oven refuses to heat, finding the right appliance repair service in Canberra can save you time, money, and headaches. Look for a team with solid experience, fast response times, and transparent pricing. A good technician should handle all major appliances — from dishwashers and freezers to dryers and fridges — and be able to come to your location, whether you’re in Fyshwick or the surrounding suburbs. Search for “appliance repair near me” and check reviews before you book. Local expertise often means faster service and better understanding of common issues in your area.</p>"
 },
 {
  "slug": "common-washing-machine-dryer-problems",
  "date": "2025-11-27",
  "title": "Common Washing Machine & Dryer Problems",
  "img": "https://fyshwickappliancesrepair.com.au/wp-content/uploads/2025/08/washing-machine-repairs-mobile.webp",
  "excerpt": "Washing machines and dryers are workhorses in the home, but they’re not invincible. Common washing machine issues include water not draining, excessive vibrations, and drum",
  "body": "<p>Washing machines and dryers are workhorses in the home, but they’re not invincible. Common washing machine issues include water not draining, excessive vibrations, and drum not spinning. Dryers often face heating problems or refuse to turn on altogether. While some small issues can be fixed at home, bigger problems require a skilled technician. In Canberra, finding an “appliance repair near me” ensures quick service, whether you’re in Fyshwick or the city centre. Our mobile repair team comes to your doorstep, equipped to get your laundry back on track the same day.</p>"
 },
 {
  "slug": "appliance-repairs-near-canberra",
  "date": "2025-11-25",
  "title": "Affordable Appliance Repairs across Canberra & Fyshwick",
  "img": "https://fyshwickappliancesrepair.com.au/wp-content/uploads/2025/08/Repair-appliance-service-6.jpg",
  "excerpt": "Appliances are part of everyday life — until they break down. When that happens, you need a repair service that’s quick, reliable, and affordable. That’s",
  "body": "<p>Appliances are part of everyday life — until they break down. When that happens, you need a repair service that’s quick, reliable, and affordable. That’s exactly what Fyshwick Appliance Repairs delivers, serving all of Canberra with trusted workmanship.</p>\n<h3>Why Canberra Trusts Us</h3>\n<ol><li>Over 30 years of repair experience</li><li>Affordable labour costs with no hidden extras</li><li>Skilled technicians who come to your doorstep</li><li>Same-day or next-day service available Canberra-wide</li></ol>\n<h3>Common Repairs We Handle</h3>\n<p>From leaking washing machines and noisy dryers to ovens that won’t heat and fridges that stop cooling — our team has seen it all. Whatever the problem, we have the tools and skills to fix it right the first time.</p>\n<h3>Serving Homes Across Canberra</h3>\n<p>Whether you’re in Fyshwick, North Canberra, South Canberra, or the surrounding suburbs, our mobile technicians are ready to help. Searching for “reliable appliance repairs in Canberra” will lead you straight to us.</p>\n<p>Don’t wait for small problems to turn into big ones — call Fyshwick Appliance Repairs today for fast, professional service at an affordable price.</p>"
 },
 {
  "slug": "the-ultimate-guide-to-appliance-maintenance-for-canberra-homes",
  "date": "2025-11-15",
  "title": "The Ultimate Guide to Appliance Maintenance for Canberra Homes",
  "img": "https://fyshwickappliancesrepair.com.au/wp-content/uploads/2025/08/fridge-repair51.webp",
  "excerpt": "Regular maintenance is the key to avoiding costly appliance repairs. For washing machines, check hoses for leaks and clean the filter monthly. Dryers need lint",
  "body": "<p>Regular maintenance is the key to avoiding costly appliance repairs. For washing machines, check hoses for leaks and clean the filter monthly. Dryers need lint traps cleared after every use to prevent fire hazards. Fridges and freezers benefit from keeping coils clean and maintaining the right temperature. Dishwashers should be run with a cleaning cycle monthly to prevent buildup. Even ovens benefit from regular deep cleaning to keep heating elements efficient. If you notice problems despite maintenance, search “appliance repair Canberra” or “appliance repair Fyshwick” to find a reliable technician who can restore your appliances quickly.</p>"
 },
 {
  "slug": "mobile-appliance-repairs-in-canberra",
  "date": "2025-10-29",
  "title": "Mobile Appliance Repairs Are the Smart Choice in Canberra",
  "img": "https://fyshwickappliancesrepair.com.au/wp-content/uploads/2025/08/appliances-repairs.jpg",
  "excerpt": "Dragging a heavy fridge or oven to a repair shop is inconvenient — and often unnecessary. Mobile appliance repairs in Canberra bring the service to",
  "body": "<p>Dragging a heavy fridge or oven to a repair shop is inconvenient — and often unnecessary. Mobile appliance repairs in Canberra bring the service to you. Our technicians handle everything on-site, from diagnosing the issue to making the repair. Whether it’s a broken dishwasher, a faulty freezer, or an oven that won’t heat, mobile repairs save time and get your appliances running faster. We service all major brands and cover Fyshwick and surrounding areas, so a quick search for “appliance repair near me” can have us at your door the same day.</p>"
 },
 {
  "slug": "trusted-reliable-appliance-repair-in-canberra",
  "date": "2025-08-25",
  "title": "Trusted & Reliable Appliance Repair in Canberra",
  "img": "https://fyshwickappliancesrepair.com.au/wp-content/uploads/2025/08/reliable-appliance-repairs-in-Canberra.webp",
  "excerpt": "When your washing machine won’t spin or your dishwasher won’t drain, the last thing you want is to waste time searching endlessly for help. That’s",
  "body": "<p>When your washing machine won’t spin or your dishwasher won’t drain, the last thing you want is to waste time searching endlessly for help. That’s why Fyshwick Appliance Repairs is trusted across Canberra for fast, affordable, and professional appliance repairs.</p>\n<h3>Affordable Repairs Without Compromise</h3>\n<p>We believe reliable service doesn’t have to come with a big price tag. Our technicians provide honest, upfront quotes and affordable labour costs — so you know exactly what to expect before the job begins.</p>\n<h3>Appliances We Fix Every Day</h3>\n<ol><li>Washing machines &amp; dryers</li><li>Dishwashers</li><li>Ovens &amp; stoves</li><li>Fridges &amp; freezers</li><li>Other household appliances</li></ol>\n<h3>Serving All of Canberra</h3>\n<p>Whether you’re in Fyshwick, Gungahlin, Tuggeranong, Belconnen, or anywhere in between — we come to you. Our fully mobile service means no hauling heavy appliances around. If your appliance has broken down or needs a service, contact Fyshwick Appliance Repairs today. With decades of experience, we’ll have your appliance working like new in no time.</p>"
 }
]

def _sec_acts():
    return f'<div class="sv-acts rv"><a class="pill-btn o" href="{TEL}">{ic("phone")} Call {PHONE}</a><a class="pill-btn n" href="#hero-quote">Book A Repair {ic("arrow")}</a></div>'

def _slugcat(c):
    return c.lower().replace(' ', '-')

def gallery_page():
    cats = ['Fridge', 'Freezer', 'Washing Machine', 'Dryer', 'Dishwasher', 'Oven']
    chips = '<button class="gp-chip on" type="button" data-f="all">All</button>' + ''.join(f'<button class="gp-chip" type="button" data-f="{_slugcat(c)}">{c}</button>' for c in cats)
    figs = ''.join(f'<figure class="gp-item" data-c="{_slugcat(c)}"><a href="{s}" class="gp-open" aria-label="View {c.lower()} repair photo"><img src="{s}" alt="{c} repair by Fyshwick Appliances Repair in Canberra" loading="lazy"></a><figcaption>{ic("wrench")} {c} Repair</figcaption></figure>' for s, c in GALLERY_PHOTOS)
    body = page_hero('Our recent repair work, across Canberra', 'Real fridges, washers, dryers, dishwashers and ovens we have repaired in Canberra homes. Browse by appliance below.', [('Gallery', None)])
    body += f"""<section class="sv-sec gp-sec px"><span class="kick rv">Gallery</span><h2 class="mid rv">Real Repairs in <em>Real Canberra Homes</em></h2>
<p class="lead rv">Every photo here is from a job our technicians completed on-site. Tap a photo to see it larger.</p>
<div class="gp-chips rv">{chips}</div><div class="gp-grid">{figs}</div>{_sec_acts()}</section>
<div class="gp-lb" hidden><button class="gp-x" type="button" aria-label="Close">&times;</button><img alt=""></div>
<script>(function(){{var cs=document.querySelectorAll('.gp-chip'),it=document.querySelectorAll('.gp-item');cs.forEach(function(b){{b.addEventListener('click',function(){{cs.forEach(function(x){{x.classList.toggle('on',x===b)}});var f=b.getAttribute('data-f');it.forEach(function(i){{i.hidden=!(f==='all'||i.getAttribute('data-c')===f)}})}})}});var lb=document.querySelector('.gp-lb'),im=lb.querySelector('img');document.querySelectorAll('.gp-open').forEach(function(a){{a.addEventListener('click',function(e){{e.preventDefault();im.src=a.href;im.alt=a.querySelector('img').alt;lb.hidden=false}})}});lb.addEventListener('click',function(e){{if(e.target!==im)lb.hidden=true}});document.addEventListener('keydown',function(e){{if(e.key==='Escape')lb.hidden=true}})}})();</script>"""
    page('gallery.html', 'Gallery | Recent Appliance Repairs in Canberra | Fyshwick Appliances Repair',
         'Photos of recent fridge, freezer, washing machine, dryer, dishwasher and oven repairs completed by Fyshwick Appliances Repair in Canberra homes.',
         body, 'gallery.html', [crumb_schema([('Gallery', 'gallery.html')])])

def _date(d):
    return _dt.date.fromisoformat(d).strftime('%-d %B %Y')

def _card(p):
    return f'<a class="bl-card rv" href="blog-{p["slug"]}.html"><span class="bl-img"><img src="{p["img"]}" alt="{html.escape(p["title"])}" loading="lazy"></span><span class="bl-b"><small>{ic("clock")} {_date(p["date"])}</small><b>{html.escape(p["title"])}</b><span class="bl-ex">{html.escape(p["excerpt"])}…</span><span class="bl-go">Read More {ic("arrow")}</span></span></a>'

def blog_pages():
    body = page_hero('Appliance repair tips, from the experts', 'Advice, maintenance tips and news from Canberra\'s mobile appliance repair team.', [('Blog', None)], reviews=False)
    body += f'<section class="sv-sec bl-sec px"><span class="kick rv">Latest articles</span><h2 class="mid rv">Tips &amp; Advice <em>From Our Technicians</em></h2><p class="lead rv">Practical guides to keep your appliances running, and what to do when they stop.</p><div class="bl-grid">{"".join(_card(p) for p in BLOG_POSTS)}</div>{_sec_acts()}</section>'
    page('blog.html', 'Blog | Appliance Repair Tips & Advice | Fyshwick Appliances Repair',
         'Appliance repair tips, maintenance guides and advice from Fyshwick Appliances Repair, Canberra\'s mobile appliance repair specialists.',
         body, 'blog.html', [crumb_schema([('Blog', 'blog.html')])])
    for p in BLOG_POSTS:
        others = [o for o in BLOG_POSTS if o['slug'] != p['slug']][:3]
        body = page_hero(p['title'], f'{p["excerpt"]}…', [('Blog', 'blog.html'), (p['title'], None)], reviews=False)
        body += f"""<section class="bp-sec px"><article class="bp-art rv"><div class="bp-meta"><span>{ic("clock")} {_date(p["date"])}</span><span>{ic("wrench")} Fyshwick Appliances Repair</span></div>
<figure class="bp-img"><img src="{p["img"]}" alt="{html.escape(p["title"])}" loading="lazy"></figure><div class="bp-body">{p["body"]}</div>
<div class="bp-cta"><div><b>Need an appliance repaired?</b><span>Our mobile technicians come to you, anywhere in Canberra.</span></div><div class="acts"><a class="pill-btn o" href="{TEL}">{ic("phone")} Call {PHONE}</a><a class="pill-btn n" href="#hero-quote">Book A Repair {ic("arrow")}</a></div></div>
<p class="bp-back"><a href="blog.html">{ic("arrow")} Back to all articles</a></p></article></section>
<section class="sv-sec bl-sec cream px"><span class="kick rv">Keep reading</span><h2 class="mid rv">More From <em>Our Blog</em></h2><div class="bl-grid">{"".join(_card(o) for o in others)}</div>{_sec_acts()}</section>"""
        art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p['title'], "datePublished": p['date'], "image": p['img'],
               "author": {"@type": "Organization", "name": "Fyshwick Appliances Repair"}, "mainEntityOfPage": BASE_URL + 'blog-' + p['slug'] + '.html'}
        page('blog-' + p['slug'] + '.html', f'{p["title"]} | Fyshwick Appliances Repair', p['excerpt'][:155], body, 'blog.html',
             [art, crumb_schema([('Blog', 'blog.html'), (p['title'], 'blog-' + p['slug'] + '.html')])], p['img'])

gallery_page()
blog_pages()
_sm = os.path.join(OUT, 'sitemap.xml')
_extra = ''.join(f'<url><loc>{BASE_URL}{u}</loc></url>' for u in ['gallery.html', 'blog.html'] + ['blog-' + p['slug'] + '.html' for p in BLOG_POSTS])
open(_sm, 'w').write(open(_sm).read().replace('</urlset>', _extra + '</urlset>'))
