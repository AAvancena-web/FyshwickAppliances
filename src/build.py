#!/usr/bin/env python3
"""Generates the static Fyshwick Appliances Repair site into ../site"""
import json, os, html, time; ASSET_V = str(int(time.time()))

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BASE_URL = 'https://aavancena-web.github.io/FyshwickAppliances/'
PHONE = '0401 756 670'
TEL = 'tel:+61401756670'
EMAIL = 'bill@fyshwickappliancesrepair.com.au'
HOURS = 'Mon–Sat, 8:00am – 5:00pm'
IMG = 'https://fyshwickappliancesrepair.com.au/wp-content/uploads/'
GOOGLE = 'https://www.google.com/maps/search/?api=1&query=Fyshwick+Appliances+Repair+Canberra'

def ic(name):
    p = {
     'phone':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
     'mail':'<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
     'pin':'<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
     'clock':'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
     'check':'<path d="M20 6 9 17l-5-5"/>',
     'arrow':'<path d="M5 12h14M13 5l7 7-7 7"/>',
     'van':'<path d="M1 6h13v10H1zM14 9h4l4 4v3h-8z"/><circle cx="5.5" cy="17.5" r="2"/><circle cx="17.5" cy="17.5" r="2"/>',
     'award':'<circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/>',
     'tag':'<path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/>',
     'layers':'<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
     'shield':'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
     'home':'<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
     'wrench':'<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
     'alert':'<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>',
     'menu':'<path d="M3 6h18M3 12h18M3 18h18"/>',
     'quote':'<path d="M3 21c3 0 7-1 7-8V5H3v7h4c0 3-1 5-4 5zM14 21c3 0 7-1 7-8V5h-7v7h4c0 3-1 5-4 5z"/>',
     'fridge':'<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M5 10h14M9 5v2M9 13v3"/>',
     'freezer':'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M3 11h18M8 4l4 3 4-3M12 14v3"/>',
     'washer':'<rect x="4" y="2" width="16" height="20" rx="2"/><circle cx="12" cy="13" r="5"/><path d="M8 6h.01M11 6h.01"/>',
     'dryer':'<rect x="4" y="2" width="16" height="20" rx="2"/><circle cx="12" cy="13" r="5"/><path d="M10 12c1-1 3 1 4 0M8 6h4"/>',
     'dish':'<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M4 7h16M8 4.5h.01M11 4.5h.01M8 12h8M8 16h8"/>',
     'oven':'<rect x="3" y="2" width="18" height="20" rx="2"/><path d="M3 7h18M7 4.5h.01M11 4.5h.01M15 4.5h.01"/><rect x="7" y="11" width="10" height="7" rx="1"/>',
     'star':'<path d="m12 2 3 7 7 .6-5.3 4.7 1.6 7.2L12 17.8 5.7 21.5l1.6-7.2L2 9.6 9 9z"/>',
    }[name]
    fill = 'currentColor' if name in ('star',) else 'none'
    return f'<svg viewBox="0 0 24 24" fill="{fill}" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

def tick():
    return f'<span class="tick">{ic("check")}</span>'

LOGO_SVG = '<svg viewBox="0 0 32 32" fill="none" aria-hidden="true"><path d="M20.5 5.5a7 7 0 0 0-8.6 8.9L4.6 21.7a2.6 2.6 0 0 0 3.7 3.7l7.3-7.3a7 7 0 0 0 8.9-8.6l-4 4-3.4-.6-.6-3.4z" fill="#F28C28"/></svg>'

SERVICES = [
 dict(slug='fridge-repairs', name='Fridge Repairs', short='Fridge', icon='fridge', img=IMG+'2025/08/service-3.jpg',
  blurb='Fridge not cooling, leaking or making strange noises? We diagnose and repair all major brands in your kitchen.',
  h1='Fridge Repairs Across Canberra',
  intro='When your fridge stops keeping food cold, it can\'t wait a week. Our mobile technicians come to your home anywhere in Canberra, find the fault and, in most cases, fix it on the spot with parts carried in the van.',
  problems=[('Fridge not cooling','Warm compartments, failed fans, thermostat or sealed-system faults.'),('Water leaking','Blocked defrost drains, split lines or faulty water inlet valves.'),('Ice build-up','Defrost heater, timer or sensor faults causing frost on the back wall.'),('Noisy operation','Worn evaporator or condenser fan motors and compressor noise.'),('Door seal problems','Torn or loose seals letting warm air in and driving up power bills.'),('Ice maker / dispenser faults','Units that stop making ice or dispensing water.')],
  offered=['Thermostat and temperature sensor replacement','Fan motor replacement','Defrost system repairs','Door seal (gasket) replacement','Water valve and dispenser repairs','Electrical and control board diagnostics'],
  faqs=[('Is it worth repairing my fridge?','Often, yes. Many common faults such as fans, thermostats, seals and defrost components are far cheaper to fix than replacing the fridge. We\'ll give you an honest opinion and an upfront quote before any work starts.'),('My fridge is running but not cold. What should I check?','Make sure the vents inside aren\'t blocked by food, the door is sealing properly and the coils at the back aren\'t clogged with dust. If it\'s still warm after that, give us a call.')]),
 dict(slug='freezer-repairs', name='Freezer Repairs', short='Freezer', icon='freezer', img=IMG+'2025/08/fridge-repair51.webp',
  blurb='Upright and chest freezers repaired on-site, from temperature faults and frost build-up to leaks and failed seals.',
  h1='Freezer Repairs Across Canberra',
  intro='A failed freezer puts a lot of food at risk. We repair upright, chest and fridge-freezer combinations at your home across Canberra, with an upfront quote before we start.',
  problems=[('Freezer not freezing','Food softening or ice cream not setting.'),('Excess frost or ice','Defrost faults causing ice to build up on walls and vents.'),('Running constantly','The motor never switching off, often a thermostat or airflow fault.'),('Water pooling','Blocked drain lines or defrost issues causing leaks.'),('Door won\'t seal','Damaged gaskets or hinges letting warm air in.'),('Unusual noises','Clicking, buzzing or grinding from fans or the compressor.')],
  offered=['Thermostat and sensor replacement','Defrost heater and timer repairs','Fan motor replacement','Door seal and hinge repairs','Drain line clearing','Electrical diagnostics'],
  faqs=[('How long will my food stay frozen if the freezer stops?','A full freezer that stays closed will usually hold for around a day; a half-full one for less. Keep the door shut and call us as early as you can.'),('Do you repair chest freezers?','Yes. We repair chest freezers, upright freezers and the freezer section of combination fridges.')]),
 dict(slug='washing-machine-repairs', name='Washing Machine Repairs', short='Washing machine', icon='washer', img=IMG+'2026/03/Washing-Machine-Repairs-3.jpg',
  blurb='Not spinning, draining or starting? We repair front and top loaders at your home and get your laundry moving again.',
  h1='Washing Machine Repairs Across Canberra',
  intro='Front loader or top loader, a broken washing machine quickly turns into a pile of laundry. We come to you, diagnose the fault and carry common parts so most repairs are done in a single visit.',
  problems=[('Not spinning','Worn belts, motor brushes, faulty lid locks or out-of-balance loads.'),('Not draining','Blocked or failed drain pumps and kinked hoses.'),('Won\'t start','Door lock, control board or power supply faults.'),('Leaking water','Perished door seals, hoses or inlet valves.'),('Loud banging or noise','Worn bearings, shock absorbers or suspension springs.'),('Error codes','We read and fix the fault behind the code.')],
  offered=['Drain pump replacement','Door lock and seal replacement','Bearing and drum repairs','Motor, belt and brush repairs','Inlet valve and hose replacement','Control board diagnostics'],
  faqs=[('Do you repair both front and top loaders?','Yes, we repair front loaders, top loaders and washer-dryer combos from all major brands.'),('My washer stopped mid-cycle full of water. What should I do?','Turn it off at the wall, don\'t force the door, and call us. We can drain it safely and find the cause.')]),
 dict(slug='dryer-repairs', name='Dryer Repairs', short='Dryer', icon='dryer', img=IMG+'2025/08/marchwood_washingmachine.jpg',
  blurb='Dryers that won\'t heat, tumble or start, repaired fast so your laundry routine is back on track.',
  h1='Dryer Repairs Across Canberra',
  intro='Canberra winters make a working dryer essential. We repair vented, condenser and heat-pump dryers in your home, with an upfront quote before any work begins.',
  problems=[('Dryer not heating','Failed elements, thermal fuses or thermostats.'),('Drum not turning','Broken drive belts, worn rollers or motor faults.'),('Won\'t start','Door switch, timer or control faults.'),('Takes too long to dry','Blocked lint paths, sensors or venting issues.'),('Squeaking or thumping','Worn drum bearings, rollers or idler pulleys.'),('Overheating or burning smell','Stop using it and call us. This needs checking promptly.')],
  offered=['Heating element replacement','Thermal fuse and thermostat replacement','Drive belt and roller replacement','Door switch and timer repairs','Sensor and control diagnostics','Lint path and airflow servicing'],
  faqs=[('Is a burning smell from my dryer dangerous?','It can be. Turn the dryer off at the wall, clean the lint filter and don\'t use it until it has been checked.'),('Do you repair heat-pump dryers?','Yes, along with vented and condenser dryers from all major brands.')]),
 dict(slug='dishwasher-repairs', name='Dishwasher Repairs', short='Dishwasher', icon='dish', img=IMG+'2025/08/service-1.jpg',
  blurb='Leaking, noisy, not draining or not cleaning properly? We\'ll have your dishwasher running like new.',
  h1='Dishwasher Repairs Across Canberra',
  intro='From dishes coming out dirty to water left in the bottom, we repair freestanding, built-in and integrated dishwashers in kitchens across Canberra.',
  problems=[('Not draining','Blocked filters, drain pumps or hoses.'),('Not cleaning properly','Blocked spray arms, circulation pump or inlet faults.'),('Leaking','Worn door seals, hoses or a faulty float switch.'),('Not filling with water','Inlet valve or pressure switch faults.'),('Won\'t start','Door latch, control board or power faults.'),('Not drying','Heating element or rinse-aid dispenser problems.')],
  offered=['Drain and circulation pump replacement','Door seal and latch repairs','Inlet valve replacement','Heating element replacement','Spray arm and filter servicing','Control board diagnostics'],
  faqs=[('Why is there water in the bottom of my dishwasher?','Usually a blocked filter, drain hose or failed drain pump. Clean the filter first; if water still sits there, we can fix it.'),('Can you repair integrated dishwashers?','Yes. We repair built-in and fully integrated models as well as freestanding units.')]),
 dict(slug='oven-repairs', name='Oven Repairs', short='Oven', icon='oven', img=IMG+'2025/08/oven-repair.jpg',
  blurb='Gas and electric ovens and stoves repaired for safe, even cooking and reliable performance.',
  h1='Oven & Stove Repairs Across Canberra',
  intro='Whether your oven won\'t heat, cooks unevenly or a cooktop element has died, we repair electric and gas ovens and cooktops in your home across Canberra.',
  problems=[('Oven not heating','Failed elements, thermostats or ignition faults.'),('Uneven cooking','Fan-forced motor, element or temperature sensor issues.'),('Element not working','Burnt-out bake, grill or cooktop elements.'),('Door won\'t close','Worn hinges or door seals letting heat escape.'),('Fan noisy or not spinning','Worn or failed fan motors.'),('Controls or timer faulty','Selector switches, clocks or control boards.')],
  offered=['Bake, grill and fan element replacement','Thermostat and sensor replacement','Fan motor replacement','Door seal and hinge repairs','Selector switch and timer repairs','Cooktop element repairs'],
  faqs=[('Do you repair gas ovens?','We repair gas and electric ovens. Any work on gas components is carried out in line with ACT requirements. Please mention it is a gas appliance when you book.'),('My oven takes forever to heat up. Is that a fault?','Often, yes. A slow-heating oven usually points to a failing element or thermostat, both of which are common, affordable repairs.')]),
]

BRANDS = ['Fisher & Paykel','Westinghouse','Electrolux','LG','Samsung','Bosch','Miele','Haier','Simpson','Hisense','Smeg','Asko']

REVIEWS = [
 ('Karen T.','Fyshwick','Absolutely fantastic service! My washing machine broke down, and they had it fixed the same day. Professional, friendly, and affordable – highly recommended!'),
 ('James L.','Narrabundah','I\'ve used Fyshwick Appliances Repair twice now—once for my fridge and once for the oven. Both times, they arrived on time, knew exactly what the problem was, and fixed it quickly.'),
 ('Melissa R.','Kingston','Reliable and honest service. They explained everything clearly and didn\'t charge a cent more than quoted. Will definitely call them again if anything else breaks!'),
]

DISTRICTS = [
 ('Inner South','Our home turf around Fyshwick and the surrounding suburbs.',['Fyshwick','Kingston','Barton','Griffith','Narrabundah','Red Hill','Forrest','Deakin','Yarralumla','Symonston']),
 ('Inner North','Older homes and apartments across the inner north.',['Braddon','Turner','O\'Connor','Dickson','Ainslie','Lyneham','Watson','Hackett','Downer','Campbell']),
 ('Belconnen','From Aranda to Macgregor and everywhere between.',['Belconnen','Bruce','Aranda','Cook','Kaleen','Giralang','Page','Scullin','Macquarie','Holt']),
 ('Gungahlin','Canberra\'s fast-growing northern suburbs.',['Gungahlin','Franklin','Harrison','Ngunnawal','Nicholls','Amaroo','Forde','Bonner','Casey','Crace']),
 ('Woden & Weston Creek','Established family suburbs in the south-west.',['Woden','Phillip','Curtin','Garran','Hughes','Mawson','Pearce','Weston','Holder','Duffy']),
 ('Tuggeranong & Molonglo','Southern suburbs and the new Molonglo Valley.',['Tuggeranong','Wanniassa','Kambah','Kaleen','Greenway','Calwell','Gordon','Coombs','Wright','Denman Prospect']),
]
# fix duplicate in Tuggeranong list
GEO = {"Fyshwick": [-35.3217, 149.1709], "Kingston": [-35.3152, 149.1466], "Barton": [-35.3073, 149.1405], "Griffith": [-35.3253, 149.1371], "Narrabundah": [-35.3357, 149.1492], "Red Hill": [-35.3334, 149.1206], "Forrest": [-35.3172, 149.1249], "Deakin": [-35.3193, 149.1031], "Yarralumla": [-35.304, 149.0986], "Symonston": [-35.3488, 149.1601], "Braddon": [-35.2708, 149.1357], "Turner": [-35.2689, 149.1246], "O'Connor": [-35.2566, 149.1156], "Dickson": [-35.2528, 149.1417], "Ainslie": [-35.2622, 149.1479], "Lyneham": [-35.2398, 149.1307], "Watson": [-35.2348, 149.1594], "Hackett": [-35.2495, 149.1635], "Downer": [-35.2438, 149.1435], "Campbell": [-35.2913, 149.1582], "Belconnen": [-35.2274, 149.0431], "Bruce": [-35.2454, 149.0916], "Aranda": [-35.2581, 149.0804], "Cook": [-35.2601, 149.0664], "Kaleen": [-35.2278, 149.1091], "Giralang": [-35.2109, 149.096], "Page": [-35.2385, 149.0499], "Scullin": [-35.2345, 149.0391], "Macquarie": [-35.2511, 149.0633], "Holt": [-35.2244, 149.0119], "Gungahlin": [-35.1789, 149.1237], "Franklin": [-35.1995, 149.1433], "Harrison": [-35.1991, 149.1561], "Ngunnawal": [-35.1728, 149.1115], "Nicholls": [-35.1872, 149.0965], "Amaroo": [-35.1696, 149.128], "Forde": [-35.1682, 149.1461], "Bonner": [-35.156, 149.143], "Casey": [-35.167, 149.0947], "Crace": [-35.2029, 149.1075], "Woden": [-35.3499, 149.094], "Phillip": [-35.347, 149.091], "Curtin": [-35.3246, 149.0774], "Garran": [-35.3414, 149.1085], "Hughes": [-35.3326, 149.0949], "Mawson": [-35.3634, 149.0989], "Pearce": [-35.3622, 149.0836], "Weston": [-35.3325, 149.0587], "Holder": [-35.3345, 149.0462], "Duffy": [-35.3346, 149.0319], "Tuggeranong": [-35.421, 149.079], "Wanniassa": [-35.3977, 149.0908], "Kambah": [-35.3862, 149.058], "Greenway": [-35.4158, 149.0648], "Calwell": [-35.4404, 149.1071], "Gordon": [-35.4567, 149.0851], "Isabella Plains": [-35.428, 149.094], "Coombs": [-35.3167, 149.0425], "Wright": [-35.3193, 149.0336], "Denman Prospect": [-35.2946, 149.027]}
DISTRICTS[5] = ('Tuggeranong & Molonglo','Southern suburbs and the new Molonglo Valley.',['Tuggeranong','Wanniassa','Kambah','Greenway','Calwell','Gordon','Isabella Plains','Coombs','Wright','Denman Prospect'])

GENERAL_FAQS = [
 ('How much does an appliance repair cost?', ['Every job is different, so we diagnose the fault first and give you an upfront quote before any repair work starts. There are no hidden fees, and you decide whether to go ahead.', 'Call us on '+PHONE+' and describe the problem; we can often give you a good idea of likely costs over the phone.']),
 ('How quickly can you come out?', ['Same-day and next-day bookings are often available, depending on where you are and how busy the day is. Call early in the day for the best chance of a same-day visit.']),
 ('Do your repairs come with a warranty?', ['Yes. Our repair work is backed by a service warranty for your peace of mind. We\'ll explain exactly what is covered when we quote the job.']),
 ('Which brands do you repair?', ['We service all major appliance brands sold in Australia, including Fisher & Paykel, Westinghouse, Electrolux, LG, Samsung, Bosch, Miele, Haier, Simpson and more. Not sure about yours? Just ask.']),
 ('Which areas do you cover?', ['We are a mobile service covering all of Canberra: the Inner North and South, Belconnen, Gungahlin, Woden, Weston Creek, Tuggeranong and Molonglo.']),
 ('How do I book a repair?', ['Call us on '+PHONE+' ('+HOURS+') or send a quote request through our website. Tell us the appliance, brand and what it\'s doing, and we\'ll arrange a time that suits you.']),
 ('Do I need to bring my appliance to you?', ['No. We are fully mobile and come to your home or business with tools and common parts, so most repairs are completed on-site in one visit.']),
 ('Do you work for landlords and property managers?', ['Yes. We regularly help landlords, tenants and property managers. We can liaise directly with tenants for access and send the invoice to the owner or agency.']),
]

NAV = [('index.html','Home'),('about.html','About'),('services.html','Services'),('faqs.html','FAQ'),('gallery.html','Gallery'),('blog.html','Blog'),('contact.html','Contact')]

def header(active):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == active else ''
        if href == 'services.html':
            sub = ''.join(f'<li><a href="{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
            items.append(f'<li class="has-sub"><a href="{href}"{cur}>{label}</a><ul class="sub">{sub}</ul></li>')
        else:
            items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>{ic("pin")} Mobile service Canberra-wide, ACT</span><span class="hide-sm">{ic("clock")} {HOURS} &nbsp;·&nbsp; <a href="mailto:{EMAIL}">{EMAIL}</a></span></div></div>
<header class="header"><div class="wrap">
<a class="logo" href="index.html" aria-label="Fyshwick Appliances Repair home"><img class="logo-img" src="{IMG}2024/07/logo-v1-removebg-preview.png" alt="Fyshwick Appliances Repair" width="204" height="57"></a>
<nav class="nav-wrap" aria-label="Main"><ul class="nav">{"".join(items)}</ul></nav>
<div class="head-cta"><a class="head-phone" href="{TEL}"><span class="ic">{ic("phone")}</span><span class="txt"><small>Call us today</small>{PHONE}</span></a><a class="btn btn-primary" href="{"#quote" if active == "contact.html" else "#hero-quote"}">Book A Repair {ic("arrow")}</a><button class="burger" aria-label="Open menu" aria-expanded="false">{ic("menu")}</button></div>
</div></header>'''

def footer():
    svcs = ''.join(f'<li><a href="{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    return f'''<footer class="footer"><div class="wrap"><div class="foot-grid">
<div><a class="logo" href="index.html"><img class="logo-img" src="{IMG}2024/07/logo-v1-removebg-preview.png" alt="Fyshwick Appliances Repair" width="204" height="57"></a>
<p>Fast, reliable and honest mobile appliance repairs across Canberra, backed by over 30 years of experience. We come to your door fully equipped to fix your appliance on-site.</p>
</div>
<div><h4>Services</h4><ul>{svcs}</ul></div>
<div><h4>Company</h4><ul><li><a href="about.html">About Us</a></li><li><a href="service-areas.html">Service Areas</a></li><li><a href="reviews.html">Customer Reviews</a></li><li><a href="faqs.html">FAQs</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h4>Get in touch</h4><ul class="foot-contact">
<li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
<li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>{ic("clock")}<span>{HOURS}</span></li>
<li>{ic("pin")}<span>Mobile service across all Canberra districts, ACT</span></li></ul></div>
</div>
<div class="foot-bottom"><span>© <span id="yr">2026</span> Fyshwick Appliances Repair. All rights reserved.</span><span>Inner South · Inner North · Belconnen · Gungahlin · Woden · Weston Creek · Tuggeranong · Molonglo</span></div></div></footer>
<div class="callbar"><a class="btn btn-primary" href="{TEL}">{ic("phone")} Call Now</a><a class="btn btn-navy" href="contact.html#quote">Get a Quote</a></div>
<button class="to-top" type="button" aria-label="Back to top"><svg class="tt-ring" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="29"/><circle class="tt-prog" cx="32" cy="32" r="29"/></svg><span class="tt-gear" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 15.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7z"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg></span><span class="tt-arrow" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg></span><span class="tt-tip">Back to top</span></button><script src="assets/js/main.js?v={ASSET_V}"></script><script src="assets/js/v2.js?v={ASSET_V}"></script>'''

def business_schema():
    return {
      "@context":"https://schema.org","@type":"HomeAndConstructionBusiness","additionalType":"https://schema.org/LocalBusiness",
      "name":"Fyshwick Appliances Repair","url":BASE_URL,"telephone":"+61401756670","email":EMAIL,
      "description":"Mobile appliance repairs across Canberra: fridges, freezers, washing machines, dryers, dishwashers and ovens.",
      "address":{"@type":"PostalAddress","addressLocality":"Canberra","addressRegion":"ACT","addressCountry":"AU"},
      "areaServed":[{"@type":"City","name":"Canberra"}]+[{"@type":"Place","name":d[0]+", Canberra"} for d in DISTRICTS],
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"08:00","closes":"17:00"}],
      "hasOfferCatalog":{"@type":"OfferCatalog","name":"Appliance repair services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s["name"]}} for s in SERVICES]}
    }

def page(fname, title, desc, body, active=None, extra_schema=None, og_img=None):
    body = title_case_headings(body + (v2_contact() if 'ph-v2' in body else '')); schemas = [business_schema()] + (extra_schema or [])
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    canon = BASE_URL + ('' if fname == 'index.html' else fname)
    og = og_img or IMG+'2025/08/washing-machine-repairs-mobile.webp'
    doc = f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{og}"><meta property="og:locale" content="en_AU">
<meta name="theme-color" content="#142D46">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23142D46'/%3E%3Cpath d='M20.5 5.5a7 7 0 0 0-8.6 8.9L4.6 21.7a2.6 2.6 0 0 0 3.7 3.7l7.3-7.3a7 7 0 0 0 8.9-8.6l-4 4-3.4-.6-.6-3.4z' fill='%23F28C28'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={ASSET_V}"><link rel="stylesheet" href="assets/css/brands.css">
{ld}
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
        f.write(doc)

# ---------- reusable sections ----------
def trustbar():
    items = [('award','30+ Years Experience','Decades of hands-on repairs'),('van','Mobile Service','We come to your home'),('layers','All Major Brands','Local & imported models'),('tag','Upfront Quotes','No hidden fees, ever')]
    return '<div class="trustbar"><div class="wrap"><div class="trust-grid reveal">' + ''.join(f'<div class="trust-item"><span class="ic">{ic(i)}</span><div><b>{t}</b><span>{s}</span></div></div>' for i,t,s in items) + '</div></div></div>'

def service_cards(exclude=None):
    tiles = []
    for s in SERVICES:
        if s['slug'] == exclude: continue
        tiles.append(f'''<a class="mo-t" href="{s["slug"]}.html"><img src="{s["img"]}" alt="{s["short"]} repair by Fyshwick Appliances Repair in Canberra" loading="lazy"><div class="mo-o"><span class="mo-ic">{ic(s["icon"])}</span><h3>{s["name"]}</h3><p>{s["blurb"]}</p><span class="mo-go">Learn More {ic("arrow")}</span></div></a>''')
    return '<div class="tiles">' + ''.join(tiles) + '</div>'

def services_section():
    return f'''<section class="svc-tiles-sec" id="services"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">Our Services</span><h2>Repairs for the Appliances You Rely on Every Day</h2><p>From the fridge to the laundry, our technicians repair all major household appliances in your home, with parts carried in the van for faster fixes.</p></div></div>
{service_cards()}
</section>'''

def about_section():
    return f'''<section class="section" id="about"><div class="wrap grid-2">
<div class="about-media reveal"><span class="am-dots" aria-hidden="true"></span><div class="main"><img src="{IMG}2025/08/service-1.jpg" alt="Fyshwick Appliances Repair technician repairing a dishwasher in a Canberra home" loading="lazy"></div><figure class="am-inset"><img src="{IMG}2025/08/appliances-repairs.jpg" alt="Fyshwick Appliances Repair branded service van" loading="lazy"><figcaption>{ic("van")} Fully Equipped Vans</figcaption></figure><div class="years"><b>30+</b><span>Years Repairing<br>Canberra Appliances</span></div></div>
<div class="about-copy reveal"><span class="eyebrow">About Us</span><h2>A Local Repair Business Canberra Has Trusted for Decades</h2>
<p style="margin-top:18px">Fyshwick Appliances Repair is led by Bill, who has been fixing household appliances for more than 30 years. Together with our small team of experienced technicians, we look after homes, rentals and businesses right across Canberra.</p>
<p>We\'re a mobile service, so there\'s no lugging a washing machine to a workshop. We arrive fully equipped, explain the fault in plain language, give you an honest quote and get the job done properly.</p>
<ul class="checks"><li>{tick()}Experienced, professional technicians</li><li>{tick()}Honest advice: repair or replace</li><li>{tick()}Respect for your home</li><li>{tick()}Work backed by a service warranty</li></ul>
<a class="btn btn-navy" style="margin-top:28px" href="about.html">Our Story {ic("arrow")}</a>
</div></div></section>'''

STATS = [('1,250', '+', 'Completed projects'), ('8,000', '+', 'Happy clients'), ('3', '+', 'Expert team'), ('1,958', '+', 'Dryers fixed')]

def stats_section():
    cards = ''.join(f'<div class="stat reveal"><b>{n}<em>{s}</em></b><span>{l}</span></div>' for n, s, l in STATS)
    return f'<section class="section stats-sec"><div class="wrap"><div class="stats">{cards}</div></div></section>'

def why_section():
    items = [('award','30+ years experience','Three decades of fixing appliances means we\'ve seen most faults before, and know how to fix them right the first time.'),
             ('home','Convenient in-home service','We come to you anywhere in Canberra, with tools and common parts on board, so most repairs are finished in one visit.'),
             ('tag','Honest, upfront quotes','You\'ll know the cost before we start. No hidden fees, no surprises, and no pressure to go ahead.'),
             ('shield','Reliable workmanship','Quality parts, careful work and a service warranty on our repairs, so your appliance keeps running.')]
    cards = ''.join(f'<div class="why reveal" style="transition-delay:{k * 90}ms"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for k,(i,t,d) in enumerate(items))
    return f'''<section class="section dark why-sec" id="why-us"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">Why Choose Us</span><h2>The Repairer You Can Confidently Invite Into Your Home</h2></div>
<div class="grid-4">{cards}</div><p class="sec-cta reveal"><a class="btn btn-white" href="about.html">Learn More About Us {ic("arrow")}</a></p></div></section>'''

def steps_section():
    st = [('Contact us','Call or send a quote request with your appliance, brand and the problem. Photos help.'),
          ('Diagnosis & quote','We find the fault and give you a clear, upfront price before any work starts.'),
          ('Schedule the repair','Pick a time that suits. Same-day and next-day visits are often available.'),
          ('Repair complete','We fix and test your appliance on-site, clean up, and back the work with a warranty.')]
    return '<section class="section alt steps-sec"><div class="wrap"><div class="sec-head center reveal"><span class="eyebrow">How It Works</span><h2>Getting Your Appliance Fixed Is Simple</h2></div><div class="steps">' + ''.join(f'<div class="step reveal"><h3>{t}</h3><p>{d}</p></div>' for t,d in st) + '</div><p class="sec-cta reveal"><a class="btn btn-navy" href="contact.html#quote">Get Started ' + ic("arrow") + '</a></p></div></section>'

def gallery_section():
    g = [(IMG+'2025/08/washing-machine-repairs-mobile.webp','Washing machine repair'),
         (IMG+'2025/08/service-1.jpg','Dishwasher repair'),
         
         (IMG+'2025/08/oven-repair.jpg','Oven repair'),
         (IMG+'2025/08/fridge-repair51.webp','Freezer repair'),
         (IMG+'2025/08/service-3.jpg','Fridge repair'),
         (IMG+'2025/08/marchwood_washingmachine.jpg','Laundry appliances'),
         (IMG+'2025/08/washing-machine-repair-Fyshwick.webp','Washing machine service')]
    def figs(hidden):
        alt = lambda t: '' if hidden else f'{t} completed by Fyshwick Appliances Repair'
        return ''.join(f'<figure><img src="{s}" alt="{alt(t)}" loading="lazy"><figcaption>{t}</figcaption></figure>' for s, t in g)
    return f'''<section class="gal-sec" id="gallery"><div class="wrap"><div class="sec-head center reveal"><span class="eyebrow">Recent Repair Work</span><h2>Real Repairs in Real Canberra Homes</h2><p>A look at some of the appliances we\'ve been working on lately.</p></div></div>
<div class="marquee"><div class="marquee-track"><div class="marquee-set">{figs(False)}</div><div class="marquee-set" aria-hidden="true">{figs(True)}</div></div></div></section>'''

def reviews_block(cta=True):
    cards = ''.join(f'<div class="review reveal"><span class="stars" style="color:var(--orange)">{ic("quote")}</span><blockquote>{html.escape(t)}</blockquote><div class="who"><span class="av">{n[0]}</span><div><b>{n}</b><small>{s}, ACT</small></div></div></div>' for n,s,t in REVIEWS)
    g = '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 13 4 4 13 4 24s9 20 20 20 20-9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="m6.3 14.7 6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>'
    c = f'<div class="reviews-cta reveal"><span class="g-logo">{g} See what Canberra customers say about us on Google</span><a class="btn btn-navy" href="{GOOGLE}" target="_blank" rel="noopener">Read Our Google Reviews {ic("arrow")}</a></div>' if cta else ''
    return f'<div class="grid-3">{cards}</div>{c}'

GREVIEWS = [('Anne', 'Local Guide', 5, 'Amazing service. Our dryer, which has been out of commission for a month, was repaired within 2 hours of my filling out the short form on the website. Brilliant service, would contact again, and would highly recommend.')]

AVATARS = {'Anne': 'https://lh3.googleusercontent.com/a-/ALV-UjWZ7_-77jXhDyboMqx10oQ4NO_NkOEn408SBirIDJx2gGL5jLof=w72-h72-p-rp-mo-ba12-br100'}

def avatar(n, cls, bg):
    if n in AVATARS:
        return f'<img class="{cls}" src="{AVATARS[n]}" alt="" width="72" height="72" loading="lazy" referrerpolicy="no-referrer">'
    return f'<span class="{cls}" style="background:{bg}" aria-hidden="true">{n[0]}</span>'

GLOGO = '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 13 4 4 13 4 24s9 20 20 20 20-9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="m6.3 14.7 6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>'

def reviews_section():
    cols = ['var(--orange)', 'var(--navy)', '#3a7d5c']
    cards = ''.join(f'''<article class="rv-card reveal"><header><span class="rv-av" style="background:{cols[i % 3]}">{n[0]}</span><div><b>{n}</b><small>{ic("pin")}{s}, ACT</small></div></header><blockquote>{html.escape(t)}</blockquote></article>''' for i, (n, s, t) in enumerate(REVIEWS))
    for n, meta, stars, t in GREVIEWS:
        g = f'''<article class="rv-card rv-google reveal"><header>{avatar(n, "rv-av", "#4f6fa8")}<div><b>{n}</b><small class="rv-src">{GLOGO}Google review · {meta}</small></div></header><div class="rv-stars" role="img" aria-label="{stars} out of 5 stars">{ic("star") * stars}</div><blockquote>{html.escape(t)}</blockquote><a class="rv-link" href="{GOOGLE}" target="_blank" rel="noopener">View on Google {ic("arrow")}</a></article>'''
        cards = cards.replace('</article>', '</article>' + g, 1)
    return f'''<section class="rv-show"><div class="rv-bg" style="background-image:url('{IMG}2025/08/service-3.jpg')" aria-hidden="true"></div><div class="wrap">
<div class="rv-head reveal"><span class="rv-kicker">Become a Fyshwick Client</span><h2>Trusted by Thousands of Canberra Homeowners, Tenants &amp; Landlords</h2></div>
<div class="rv-stage">{cards}</div></div></section>'''

def rq_section():
    """Home-v2 style review marquee, used on the classic homepage."""
    allrev = [(n, f'{s}, ACT', t, False) for n, s, t in REVIEWS]
    for n, meta, st, t in GREVIEWS:
        allrev.insert(1, (n, f'Google review · {meta}', t, True))
    cols = ['var(--orange)', '#4f6fa8', 'var(--navy)', '#3a7d5c']
    def rq():
        out = []
        for i, (n, m, t, g) in enumerate(allrev):
            gmark = f'<span class="rq-g" title="Google review">{GLOGO}</span>' if g else ''
            out.append(f'<article class="rq"><div class="rq-stars" role="img" aria-label="5 out of 5 stars">{ic("star") * 5}</div><blockquote>&ldquo;{html.escape(t)}&rdquo;</blockquote><footer>{avatar(n, "rq-av", cols[i % 4])}<span><b>{n}</b><small>{m}</small></span>{gmark}</footer></article>')
        return ''.join(out)
    return f'''<section class="rq-sec" id="reviews"><div class="wrap"><div class="sec-head center reveal"><span class="eyebrow">Customer Reviews</span><h2>Stories from Canberra Homes</h2></div></div>
<div class="rq-marquee reveal"><div class="rq-track"><div class="rq-set">{rq()}</div><div class="rq-set" aria-hidden="true">{rq()}</div></div></div>
</section>'''

def fq_section(items):
    """Home-v2 style FAQ accordion, used on the classic homepage."""
    qs = ''.join(f'<details class="fq" name="fq"{" open" if i == 0 else ""}><summary>{q}<span class="fq-x" aria-hidden="true"></span></summary><div class="fq-a">{"".join(f"<p>{x}</p>" for x in (a if isinstance(a, list) else [a]))}</div></details>' for i, (q, a) in enumerate(items))
    return f'''<section class="fq-sec" id="faq"><div class="wrap fq-grid">
<div class="fq-l reveal"><span class="eyebrow">FAQs</span><h2>Questions Before You Book</h2><p>Short answers to what Canberra homeowners usually ask first. Anything else, just give us a call.</p>
<div class="fq-cta"><span class="fq-av">{ic("wrench")}</span><b>Still wondering about something?</b><a class="btn btn-primary fq-call" href="{TEL}">Call Us {ic("arrow")}</a></div>
<a class="btn btn-navy" href="faqs.html" style="margin-top:26px">See All FAQs {ic("arrow")}</a></div>
<div class="fq-r reveal">{qs}</div></div></section>'''

def areas_section():
    sub = []
    for d in DISTRICTS: sub += d[2][:4]
    lis = ''.join(f'<li><button class="area-btn" type="button" data-q="{html.escape(s)}" aria-pressed="false">{ic("pin")}{s}</button></li>' for s in sub)
    return f'''<section class="section"><div class="wrap grid-2">
<div class="reveal"><span class="eyebrow">Service Areas</span><h2>Mobile Appliance Repairs Right Across Canberra</h2><p style="margin:16px 0 26px">From Gungahlin to Tuggeranong, we bring the workshop to your door. Here are just some of the suburbs we visit every week. Tap a suburb to see it on the map.</p><ul class="areas">{lis}</ul><a class="btn btn-navy" style="margin-top:28px" href="service-areas.html">View All Service Areas {ic("arrow")}</a></div>
<div class="map-card reveal"><iframe id="area-map" title="Map of Canberra service area" loading="lazy" src="https://maps.google.com/maps?q=Canberra%20ACT&z=10&output=embed"></iframe></div>
</div></section>'''

def faq_html(items):
    out = []
    for q, a in items:
        ans = ''.join(f'<p>{x}</p>' for x in (a if isinstance(a, list) else [a]))
        out.append(f'<details class="reveal"><summary>{q}</summary><div class="ans">{ans}</div></details>')
    return '<div class="faq">' + ''.join(out) + '</div>'

def faq_schema(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":' '.join(a if isinstance(a,list) else [a])}} for q,a in items]}

def quote_form(preselect=None):
    opts = ''.join(f'<option{" selected" if s["name"]==preselect else ""}>{s["name"]}</option>' for s in SERVICES) + '<option>Other appliance</option>'
    return f'''<form class="form" novalidate>
<div><label for="q-name">Your name</label><input id="q-name" name="name" autocomplete="name" required></div>
<div><label for="q-phone">Phone</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
<div><label for="q-email">Email</label><input id="q-email" name="email" type="email" autocomplete="email"></div>
<div><label for="q-suburb">Suburb</label><input id="q-suburb" name="suburb" autocomplete="address-level2" placeholder="e.g. Kingston" required></div>
<div><label for="q-app">Appliance</label><select id="q-app" name="appliance" required><option value="">Select appliance</option>{opts}</select></div>
<div><label for="q-brand">Brand (if known)</label><input id="q-brand" name="brand" placeholder="e.g. Fisher &amp; Paykel"></div>
<div class="full"><label for="q-msg">What\'s the problem?</label><textarea id="q-msg" name="message" placeholder="e.g. Washing machine won\'t drain and shows error E21"></textarea></div>
<p class="note full">Have photos of the appliance or error code? Attach them to the email that opens, or text them to <a href="sms:+61401756670">{PHONE}</a>.</p>
<div class="full"><button class="btn btn-primary" type="submit">Request My Quote {ic("arrow")}</button></div>
<p class="form-ok full" role="status">Thanks! Your email app should open with your details ready to send. Prefer to talk? Call {PHONE}.</p>
</form>'''

def hero_form():
    opts = ''.join(f'<option>{s["name"]}</option>' for s in SERVICES) + '<option>Other appliance</option>'
    return f'''<div class="hero-card" id="hero-quote"><h2>Request a Free Quote</h2><p>Tell us what\'s wrong and we\'ll get back to you within one business day.</p>
<form class="form form-compact" novalidate>
<div><label for="h-name">Your name</label><input id="h-name" name="name" autocomplete="name" required></div>
<div><label for="h-phone">Phone</label><input id="h-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
<div><label for="h-suburb">Suburb</label><input id="h-suburb" name="suburb" autocomplete="address-level2" placeholder="e.g. Kingston" required></div>
<div><label for="h-app">Appliance</label><select id="h-app" name="appliance" required><option value="">Select</option>{opts}</select></div>
<div class="full"><label for="h-msg">What\'s the problem?</label><textarea id="h-msg" name="message" rows="2" placeholder="e.g. Fridge not cooling"></textarea></div>
<div class="full"><button class="btn btn-primary" type="submit">Get My Quote {ic("arrow")}</button></div>
<p class="form-ok full" role="status">Thanks! Your email app should open with your details ready to send.</p>
</form><p class="hero-card-foot">{ic("phone")} Prefer to talk? <a href="{TEL}">{PHONE}</a></p></div>'''

def quote_section(preselect=None, sid='quote'):
    return f'''<section class="section" id="{sid}"><div class="wrap"><div class="quote-wrap reveal">
<div class="quote-info"><span class="eyebrow">Get a Quote</span><h2>Appliance Playing Up? Let\'s Get It Fixed.</h2><p>Call for the fastest response, or send a few details and we\'ll get back to you within one business day with a time and an upfront quote.</p>
<ul class="contact-list"><li><span class="ic">{ic("phone")}</span><div><small>Call us</small><a href="{TEL}">{PHONE}</a></div></li><li><span class="ic">{ic("mail")}</span><div><small>Email</small><a href="mailto:{EMAIL}" style="font-size:.92rem">{EMAIL}</a></div></li><li><span class="ic">{ic("clock")}</span><div><small>Hours</small><span>{HOURS}</span></div></li></ul></div>
<div class="quote-form"><h3 style="margin-bottom:20px">Request a Quote</h3>{quote_form(preselect)}</div>
</div></div></section>'''

def cta_band(text='Need an appliance repaired today?', sub='Same-day and next-day bookings are often available across Canberra.'):
    return f'<section class="section" style="padding-top:0"><div class="wrap"><div class="cta-band reveal"><div><h2>{text}</h2><p>{sub}</p></div><div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-navy" href="{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn btn-white" href="#quote">Request a Quote {ic("arrow")}</a></div></div></div></section>'

HERO_IMG = 'assets/img/uOUoaDU29DbxGO_lNDZZSe5CHzKwHBsIkRQpsD5ua2x8GqMYUSlGMY889BoUh432BZ7d2ydlYmmFlBTncFsBqBYvKPtmR6OjinNtBRiJaJeoHtKzwVSltOeXH-4wA9HCgY192qM5wDeyiwuymtBPGzhwjN7tWUkspaz5JFSDZZBX8TCn8GSq4xupJjwC1FDV.jfif'

def v2_form():
    """Homepage (v2) 'Book A Repair' form, reused in inner-page banners."""
    return f'''<div class="hf-wrap">
<span class="hf-dots" aria-hidden="true"></span>
<div class="v-form v-hform" id="hero-quote">
<div class="hf-head"><span class="hf-ic"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 5.5a6 6 0 0 0-7.6 7.7L4.6 20.5a2.6 2.6 0 0 0 3.7 3.7l7.3-7.3a6 6 0 0 0 7.7-7.6l-3.6 3.6-3.1-.6-.6-3.1z"/><path d="m6 4 3.5 3.5-1.5 1.5L4.5 5.5z"/><path d="m9 8.5 8 8"/><path d="m18.5 18 5.5 5.5a2 2 0 0 1-2.8 2.8L15.7 20.8"/></svg></span><div><span class="hf-t">Book A Repair</span><small>We'll get back to you within one business day</small></div></div>
<form class="v-q" novalidate>
<fieldset class="hf-apps full"><legend>Which appliance? <span class="hf-hint">Tap one to start</span></legend><div class="hf-grid">{"".join(f'<label class="hf-app"><input type="radio" name="appliance" value="{x["name"]}" required><span>{ic(x["icon"])}<b>{x["short"].replace("Washing machine", "Washer")}</b></span></label>' for x in SERVICES)}<span class="hf-pointer" aria-hidden="true"><span class="hf-tap"></span><svg viewBox="0 0 32 32"><path d="M12 3.5a2.5 2.5 0 0 1 5 0V13l1.2-.3a2.4 2.4 0 0 1 2.9 1.6l.1.4 1-.2a2.4 2.4 0 0 1 2.9 2v.3l.6-.1a2.3 2.3 0 0 1 2.7 2.3v4.8a8.5 8.5 0 0 1-8.5 8.2h-2.2a8.5 8.5 0 0 1-6.9-3.6l-5.1-7.2a2.4 2.4 0 0 1 3.6-3.1L12 21z" fill="#fff" stroke="#142D46" stroke-width="1.8" stroke-linejoin="round"/></svg></span></div></fieldset>
<div><label for="hq-name">Your name</label><input id="hq-name" name="name" autocomplete="name" required></div>
<div><label for="hq-phone">Phone</label><input id="hq-phone" name="phone" type="tel" autocomplete="tel" required></div>
<div><label for="hq-sub">Suburb</label><input id="hq-sub" name="suburb" autocomplete="address-level2" placeholder="e.g. Kingston" required></div>
<div><label for="hq-msg">What's it doing?</label><input id="hq-msg" name="message" placeholder="e.g. Not cooling"></div>
<div class="full"><button class="pill-btn o" type="submit">{ic("wrench")} Book My Repair</button></div>
<p class="ok full" role="status">Thanks! Your email app should open with your details ready to send.</p>
</form><p class="hf-foot">{ic("phone")} Prefer to talk? <a href="{TEL}">{PHONE}</a></p></div>
</div>'''

def brands_strip():
    """'We repair all major brands' logo slider from the homepage banner."""
    logos = [('fisher-paykel', 'Fisher & Paykel'), ('westinghouse', 'Westinghouse'), ('electrolux', 'Electrolux'), ('samsung', 'Samsung'), ('bosch', 'Bosch'), ('lg', 'LG'), ('miele', 'Miele'), ('siemens', 'Siemens'), ('asko', 'Asko'), ('whirlpool', 'Whirlpool'), ('panasonic', 'Panasonic'), ('technika', 'Technika')]
    logo_set = ''.join(f'<span class="bl bl-{k}" role="img" aria-label="{n}"></span>' for k, n in logos)
    return f'<div class="hb"><small>We repair all major brands</small><div class="hb-vp"><div class="hb-track"><div class="hb-set">{logo_set}</div><div class="hb-set" aria-hidden="true">{logo_set}</div></div></div></div>'

SMALL_WORDS = {'a', 'an', 'the', 'and', 'or', 'but', 'nor', 'for', 'of', 'in', 'on', 'to', 'at', 'by', 'as', 'vs'}

def title_case(t):
    ws = t.split(' ')
    return ' '.join(w if (0 < k < len(ws) - 1 and w.lower() in SMALL_WORDS) else (w[:1].upper() + w[1:]) for k, w in enumerate(ws))

def title_case_headings(body):
    """Title-case h1/h2 headings and eyebrow labels on the classic-template pages."""
    import re
    body = re.sub(r'(<h[12][^>]*>)([^<]+)(</h[12]>)', lambda m: m[1] + title_case(m[2]) + m[3], body)
    return re.sub(r'(<span class="eyebrow">)([^<]+)(</span>)', lambda m: m[1] + title_case(m[2]) + m[3], body)

def v2_stats():
    """Homepage (v2) stats section, reused on inner pages."""
    return f'''<section class="v-stats px"><div class="st-bg" aria-hidden="true"><svg class="st-net st-cl" viewBox="0 0 300 160"><path class="nb" d="M0 40 H130 L170 80 H260"/><path class="nf" d="M0 40 H130 L170 80 H260"/><circle class="nd" cx="260" cy="80" r="5"/><circle class="nc" cx="260" cy="80" r="4"/></svg><svg class="st-net st-cr" viewBox="0 0 300 160"><path class="nb" d="M300 120 H170 L130 80 H40"/><path class="nf" d="M300 120 H170 L130 80 H40" style="animation-delay:-3s"/><circle class="nd" cx="40" cy="80" r="5" style="animation-delay:-1.3s"/><circle class="nc" cx="40" cy="80" r="4"/></svg><svg class="st-t t1" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="m15 12-8.4 8.4a1.5 1.5 0 1 1-3-3L12 9"/><path d="m18 15 4-4"/><path d="m21.5 11.5-1.9-1.9a2 2 0 0 1-.6-1.4V7l-2.3-2.3a6 6 0 0 0-4.2-1.7L9 3l.9.8A6.2 6.2 0 0 1 12 8.4V10l2 2h1.2a2 2 0 0 1 1.4.6l1.9 1.9"/></g></svg><svg class="st-t t2" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="2" width="14" height="20" rx="2.5"/><rect x="7.5" y="4.5" width="9" height="5" rx="1"/><circle cx="12" cy="15" r="3.2"/><path d="M12 15l1.8-1.8M8 20h.01M16 20h.01"/></g></svg><svg class="st-t t3" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 3.5l6 6-2.5 2.5-6-6z"/><path d="M12 6l-6.5 6.5 6 6L18 12"/><path d="M5.5 12.5 2 21l8.5-3.5"/></g></svg><svg class="st-t t4" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/></g></svg><svg class="st-t t5" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3c-2 3-2 6 0 8l2 2"/><path d="M15 3c2 3 2 6 0 8l-2 2"/><path d="M11 13l-5 8M13 13l5 8"/><circle cx="12" cy="12.5" r="1.2"/></g></svg><svg class="st-t t6" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20.0 12.0 L21.9 13.6 L21.5 15.1 L19.1 15.6 L18.5 16.7 L19.1 19.1 L17.9 20.1 L15.6 19.1 L14.5 19.6 L13.6 21.9 L12.0 22.0 L10.7 19.9 L9.5 19.6 L7.5 20.9 L6.1 20.1 L6.3 17.7 L5.5 16.7 L3.1 16.5 L2.5 15.1 L4.1 13.3 L4.0 12.0 L2.1 10.4 L2.5 8.9 L4.9 8.4 L5.5 7.3 L4.9 4.9 L6.1 3.9 L8.4 4.9 L9.5 4.4 L10.4 2.1 L12.0 2.0 L13.3 4.1 L14.5 4.4 L16.5 3.1 L17.9 3.9 L17.7 6.3 L18.5 7.3 L20.9 7.5 L21.5 8.9 L19.9 10.7Z"/><circle cx="12" cy="12" r="3.5"/></g></svg><svg class="st-t t7" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22v-5M9 8V2M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8z"/></g></svg><svg class="st-t t8" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5l8.2 4.75v9.5L12 21.5l-8.2-4.75v-9.5z"/><circle cx="12" cy="12" r="3.5"/></g></svg></div>
<div class="st-grid">
<div class="st rv"><b><span>1,250</span><em>+</em></b><span>Completed projects</span></div>
<div class="st rv"><b><span>8,000</span><em>+</em></b><span>Happy clients</span></div>
<div class="st rv"><b><span>3</span><em>+</em></b><span>Expert team</span></div>
<div class="st rv"><b><span>1,958</span><em>+</em></b><span>Dryers fixed</span></div>
</div></section>'''

def v2_why():
    """Homepage (v2) Why Choose Us section, reused on inner pages."""
    why = [('wrench', 'Professional Technicians', 'Our experienced, certified technicians deliver expert repairs with attention to detail.'),
           ('award', 'Competitive Services', 'High-quality repairs at fair prices, with no hidden fees and no surprises.'),
           ('clock', 'Fast Turnaround', 'We aim to complete most repairs on the spot, minimising downtime for your appliances.'),
           ('home', 'Trustworthy', 'We show up on time, communicate clearly, and treat your home with respect.'),
           ('shield', 'Warranty on Repairs', 'All work is backed by a service warranty for your peace of mind.'),
           ('tag', 'Flexible Pricing', 'We offer transparent, flexible pricing options to suit your needs and budget.')]
    why_items = [f'<button class="wy-item" type="button" aria-expanded="false"><i>{ic(k)}</i><span><b>{t}</b><small>{d}</small></span></button>' for k, t, d in why]
    why_l, why_r = ''.join(why_items[:3]), ''.join(why_items[3:])
    return f'''<section class="v-why px" id="why-us">
<span class="kick rv">Why choose us</span>
<h2 class="mid rv">Great reasons to hire us.</h2>
<p class="lead rv">Here's what you can expect every time we come to your door.</p>
<div class="wy-stage">
<div class="wy-col l">{why_l}</div>
<div class="wy-mid rv"><span class="wy-ring" aria-hidden="true"></span><img class="wy-man" src="{IMG}2024/07/why_2.png" alt="Fyshwick Appliances Repair technician in uniform" loading="lazy"><figure class="wy-van"><img src="{IMG}2025/08/appliances-repairs.jpg" alt="Fyshwick Appliances Repair branded service van" loading="lazy"><figcaption>{ic("van")} Fully Equipped Service Vans</figcaption></figure><span class="wy-badge"><b>30+</b>Years Experience</span></div>
<div class="wy-col r">{why_r}</div>
</div></section>'''

def v2_steps():
    """Homepage (v2) How It Works section, reused on inner pages."""
    steps = [('Tell us what\'s wrong', 'Call or send a quick quote request with the appliance, brand and what it\'s doing. Photos help.'),
             ('Get an honest quote', 'We diagnose the fault and give you a clear, upfront price before any work starts. No hidden fees.'),
             ('We come to you', 'Pick a time that suits. Same-day and next-day visits are often available across Canberra.'),
             ('Fixed, tested, warrantied', 'We repair and test your appliance on-site, clean up after ourselves and back the work with a service warranty.')]
    hammer = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="29" y="22" width="6" height="38" rx="3" fill="#8a5a33"/><rect x="29" y="44" width="6" height="16" rx="3" fill="#142D46"/><path d="M14 10h30l8 6v8H14a4 4 0 0 1-4-4v-6a4 4 0 0 1 4-4z" fill="#F28C28"/><path d="M44 10l8 6v8h-8z" fill="#d9761a"/></svg>'
    step_ic = ['phone', 'tag', 'van', 'check']
    steps_html = ''.join(f'<div class="hw-c hw-c{i + 1}"><span class="hw-n">{i + 1}</span><div class="hw-b"><span class="hw-ic">{ic(step_ic[i])}</span><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(steps))
    return f'''<section class="v-steps px" id="how">
<div class="hw-head"><span class="kick">How it works</span><h2 class="mid">From broken to fixed in four steps.</h2><p class="lead">No hauling appliances anywhere. We bring the workshop to your kitchen or laundry.</p></div>
<div class="hw-wrap"><div class="hw-track" aria-hidden="true"><span class="hw-fill"></span><span class="hw-tool">{hammer}<i class="hw-spark"></i></span></div><div class="hw-grid">{steps_html}</div></div>
</section>'''

def v2_contact():
    """Homepage (v2) 'Get a quote' contact panel, shown above the footer on inner pages."""
    return f'''<section class="v-ct px" id="quote">
<div class="ct-card rv">
<div class="ct-l"><span class="kick">Get a quote</span><h2>Appliance playing up? Let\'s get it fixed.</h2><p>Call for the fastest response, or send a few details and we\'ll get back to you within one business day with a time and an upfront quote.</p>
<ul class="ct-list"><li><span class="ct-li-ic">{ic("phone")}</span><div><small>Call us</small><a href="{TEL}">{PHONE}</a></div></li><li><span class="ct-li-ic">{ic("mail")}</span><div><small>Email</small><a href="mailto:{EMAIL}" class="ct-em">{EMAIL}</a></div></li><li><span class="ct-li-ic">{ic("clock")}</span><div><small>Hours</small><span>{HOURS}</span></div></li></ul></div>
<div class="ct-r"><div class="v-form v-hform ct-f" id="contact-quote">
<div class="hf-head"><span class="hf-ic"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 5.5a6 6 0 0 0-7.6 7.7L4.6 20.5a2.6 2.6 0 0 0 3.7 3.7l7.3-7.3a6 6 0 0 0 7.7-7.6l-3.6 3.6-3.1-.6-.6-3.1z"/><path d="m6 4 3.5 3.5-1.5 1.5L4.5 5.5z"/><path d="m9 8.5 8 8"/><path d="m18.5 18 5.5 5.5a2 2 0 0 1-2.8 2.8L15.7 20.8"/></svg></span><div><span class="hf-t">Book A Repair</span><small>We'll get back to you within one business day</small></div></div>
<form class="v-q" novalidate>
<fieldset class="hf-apps full"><legend>Which appliance? <span class="hf-hint">Tap one to start</span></legend><div class="hf-grid">{"".join(f'<label class="hf-app"><input type="radio" name="appliance" value="{x["name"]}" required><span>{ic(x["icon"])}<b>{x["short"].replace("Washing machine", "Washer")}</b></span></label>' for x in SERVICES)}<span class="hf-pointer" aria-hidden="true"><span class="hf-tap"></span><svg viewBox="0 0 32 32"><path d="M12 3.5a2.5 2.5 0 0 1 5 0V13l1.2-.3a2.4 2.4 0 0 1 2.9 1.6l.1.4 1-.2a2.4 2.4 0 0 1 2.9 2v.3l.6-.1a2.3 2.3 0 0 1 2.7 2.3v4.8a8.5 8.5 0 0 1-8.5 8.2h-2.2a8.5 8.5 0 0 1-6.9-3.6l-5.1-7.2a2.4 2.4 0 0 1 3.6-3.1L12 21z" fill="#fff" stroke="#142D46" stroke-width="1.8" stroke-linejoin="round"/></svg></span></div></fieldset>
<div><label for="cq-name">Your name</label><input id="cq-name" name="name" autocomplete="name" required></div>
<div><label for="cq-phone">Phone</label><input id="cq-phone" name="phone" type="tel" autocomplete="tel" required></div>
<div><label for="cq-sub">Suburb</label><input id="cq-sub" name="suburb" autocomplete="address-level2" placeholder="e.g. Kingston" required></div>
<div><label for="cq-msg">What's it doing?</label><input id="cq-msg" name="message" placeholder="e.g. Not cooling"></div>
<div class="full"><button class="pill-btn o" type="submit">{ic("wrench")} Book My Repair</button></div>
<p class="ok full" role="status">Thanks! Your email app should open with your details ready to send.</p>
</form><p class="hf-foot">{ic("phone")} Prefer to talk? <a href="{TEL}">{PHONE}</a></p></div></div>
</div>
</section>'''

HX_BG = '''<div class="hx-bg" aria-hidden="true"><div class="hx-grid"></div>
<svg class="hx-i hx-fridge" viewBox="0 0 124 214"><g fill="none" stroke="#142D46" stroke-opacity=".11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="120" height="210" rx="14"/><path d="M2 80h120M20 28v30M20 106v40"/></g></svg>
<svg class="hx-i hx-wrench" viewBox="0 0 100 100"><g fill="none" stroke="#F28C28" stroke-opacity=".35" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path transform="translate(50 50) rotate(-35) translate(-48 -48) scale(4)" d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/></g></svg>
<svg class="hx-i hx-gears" viewBox="0 0 130 110"><g fill="none" stroke="#F28C28" stroke-opacity=".35" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path transform="translate(48 58)" d="M32.0 0.0 L39.5 6.3 L38.0 12.4 L28.5 14.5 L25.9 18.8 L28.3 28.3 L23.5 32.4 L14.5 28.5 L9.9 30.4 L6.3 39.5 L0.0 40.0 L-5.0 31.6 L-9.9 30.4 L-18.2 35.6 L-23.5 32.4 L-22.6 22.6 L-25.9 18.8 L-35.6 18.2 L-38.0 12.4 L-31.6 5.0 L-32.0 0.0 L-39.5 -6.3 L-38.0 -12.4 L-28.5 -14.5 L-25.9 -18.8 L-28.3 -28.3 L-23.5 -32.4 L-14.5 -28.5 L-9.9 -30.4 L-6.3 -39.5 L-0.0 -40.0 L5.0 -31.6 L9.9 -30.4 L18.2 -35.6 L23.5 -32.4 L22.6 -22.6 L25.9 -18.8 L35.6 -18.2 L38.0 -12.4 L31.6 -5.0Z"/><circle cx="48" cy="58" r="12"/><path transform="translate(100 26)" d="M17.0 0.0 L21.6 4.3 L20.3 8.4 L14.1 9.4 L12.0 12.0 L12.2 18.3 L8.4 20.3 L3.3 16.7 L0.0 17.0 L-4.3 21.6 L-8.4 20.3 L-9.4 14.1 L-12.0 12.0 L-18.3 12.2 L-20.3 8.4 L-16.7 3.3 L-17.0 0.0 L-21.6 -4.3 L-20.3 -8.4 L-14.1 -9.4 L-12.0 -12.0 L-12.2 -18.3 L-8.4 -20.3 L-3.3 -16.7 L-0.0 -17.0 L4.3 -21.6 L8.4 -20.3 L9.4 -14.1 L12.0 -12.0 L18.3 -12.2 L20.3 -8.4 L16.7 -3.3Z" stroke-opacity=".25"/><circle cx="100" cy="26" r="6" stroke-opacity=".25"/></g></svg>
<svg class="hx-i hx-washer" viewBox="0 0 194 224"><g fill="none" stroke="#142D46" stroke-opacity=".11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="190" height="220" rx="18"/><path d="M2 48h190"/><circle cx="30" cy="25" r="7"/><circle cx="54" cy="25" r="7"/><rect x="122" y="17" width="50" height="16" rx="6"/><circle cx="97" cy="137" r="62"/><circle cx="97" cy="137" r="44"/><path d="M70 122c12-10 30-10 42 2"/></g></svg>
<svg class="hx-i hx-oven" viewBox="0 0 204 194"><g fill="none" stroke="#142D46" stroke-opacity=".11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="200" height="190" rx="16"/><path d="M2 46h200"/><circle cx="32" cy="24" r="7"/><circle cx="60" cy="24" r="7"/><circle cx="88" cy="24" r="7"/><rect x="30" y="72" width="144" height="92" rx="10"/><path d="M62 92h80"/></g></svg>
<svg class="hx-i hx-tools" viewBox="0 0 420 120"><g fill="none" stroke="#142D46" stroke-opacity=".11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(10 70) rotate(-10)"><path d="M0 0h86l14 10v12l-14 10H0z"/><path d="M100 16h120"/><path d="M220 16l18-6v12z"/></g><path d="M250 40c40-30 80 40 120 10" stroke-dasharray="2 10"/><g transform="translate(386 40)"><rect x="-14" y="-6" width="28" height="30" rx="6"/><path d="M-6-6v-14M6-6v-14"/></g></g></svg>
</div>'''

def split_title(t):
    """Two-tone banner title like the homepage: first part navy, last part orange."""
    import re
    t = t.strip()
    if ',' in t:
        a, b = t.rsplit(',', 1); a += ','
    else:
        m = list(re.finditer(r'\s(across|in|for)\s', t, re.I))
        if m:
            a, b = t[:m[-1].start()], t[m[-1].start() + 1:]
        else:
            w = t.split(' ')
            k = max(1, len(w) - 2) if len(w) > 2 else 1
            a, b = ' '.join(w[:k]), ' '.join(w[k:])
    b = b.strip()
    return f'<span class="l1">{title_case(a)}</span><br><em>{b[:1].upper() + title_case(b)[1:]}</em>'

def page_hero(h1, p, crumbs, bg=None, ctas=True, reviews=True):
    bg = bg or HERO_IMG; cr = '<ol class="crumbs"><li><a href="index.html">Home</a></li>' + ''.join(f'<li>{c}</li>' if not href else f'<li><a href="{href}">{c}</a></li>' for c, href in crumbs) + '</ol>'
    bgd = f'<div class="bg" style="background-image:url(\'{bg}\')"></div>' if bg else ''
    ct = f'<div class="acts"><a class="pill-btn o" href="{TEL}">{ic("phone")} Call {PHONE}</a><a class="pill-btn n" href="{"#hero-quote" if ctas else "#quote"}">Book A Repair {ic("arrow")}</a></div>'
    return f'<section class="v-hero px ph-v2{"" if ctas else " no-form"}">{HX_BG}<div class="hx-l">{cr}<span class="tag"><b>30+ YEARS</b> Mobile appliance repairs · Canberra</span><h1>{split_title(h1)}</h1><p class="lead">{p}</p>{ct}{brands_strip()}</div>{v2_form() if ctas else ""}</section>' + (rq_section() if reviews else '')

def crumb_schema(trail):
    items = [{"@type":"ListItem","position":1,"name":"Home","item":BASE_URL}]
    for i,(n,u) in enumerate(trail,2): items.append({"@type":"ListItem","position":i,"name":n,"item":BASE_URL+u})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}

# ---------- pages ----------
def home():
    hero = f'''<section class="hero"><div class="hero-bg" style="background-image:url('assets/img/uOUoaDU29DbxGO_lNDZZSe5CHzKwHBsIkRQpsD5ua2x8GqMYUSlGMY889BoUh432BZ7d2ydlYmmFlBTncFsBqBYvKPtmR6OjinNtBRiJaJeoHtKzwVSltOeXH-4wA9HCgY192qM5wDeyiwuymtBPGzhwjN7tWUkspaz5JFSDZZBX8TCn8GSq4xupJjwC1FDV.jfif')" role="img" aria-label="Fyshwick Appliances Repair technician repairing a washing machine in a Canberra kitchen"></div><div class="wrap">
<div><span class="badge-pill"><b>30+ YEARS</b> Canberra\'s mobile appliance specialists</span>
<h1>Reliable Appliance Repairs <em>Across Canberra</em></h1>
<p class="lead">Over 30 years of experience fixing fridges, washing machines, dryers, dishwashers and ovens, repaired in your home by technicians you can trust.</p>
<div class="hero-ctas"><a class="btn btn-primary" href="{TEL}">{ic("phone")} Call Now · {PHONE}</a><a class="btn btn-white" href="#hero-quote">Request a Quote {ic("arrow")}</a></div>
<ul class="hero-ticks"><li>{tick()}30+ Years Experience</li><li>{tick()}Mobile Service</li><li>{tick()}Same &amp; Next-Day Bookings</li></ul></div>
{hero_form()}
</div></section>'''
    body = hero + trustbar() + rq_section() + services_section() + about_section() + stats_section() + why_section() + steps_section() + gallery_section() + areas_section() + \
        fq_section(GENERAL_FAQS[:6]) + \
        quote_section()
    page('home-classic.html','Appliance Repairs Canberra | Mobile Repair Specialists | Fyshwick Appliances Repair',
         'Reliable in-home appliance repairs across Canberra. 30+ years experience repairing fridges, freezers, washing machines, dryers, dishwashers & ovens. Upfront quotes. Call 0401 756 670.',
         body, 'index.html', [faq_schema(GENERAL_FAQS[:6])])

def about():
    body = page_hero('Local appliance repair experts, for over 30 years','Meet Bill and the team behind Fyshwick Appliances Repair: Canberra\'s mobile appliance repair specialists.',[('About Us',None)], IMG+'2025/08/appliances-repairs.jpg')
    body += about_section().replace('<a class="btn btn-outline" style="margin-left:auto" href="about.html">Our story</a>','')
    body += f'''<section class="v-hww px"><div class="hww-grid">
<div class="hww-copy rv"><span class="kick">How we work</span><h2 class="mid">Straightforward,<br><em>Honest Service</em></h2>
<p style="margin-top:16px">We started out with a simple idea that still guides us today: turn up when we say we will, tell people the truth about their appliance, and fix it properly. That approach has kept Canberra households calling us back for over three decades.</p>
<p style="margin-top:14px">Because we\'re mobile, our vans are set up as workshops on wheels. We carry tools and commonly needed parts for all major brands so most jobs are diagnosed and repaired in a single visit, with no need to take your appliance anywhere.</p>
<p style="margin-top:14px">If a repair doesn\'t make financial sense, we\'ll say so. We\'d rather give you honest advice than sell you a repair you don\'t need.</p></div>
<figure class="hww-media rv"><img src="{IMG}2025/08/appliances-repairs.jpg" alt="Fyshwick Appliances Repair branded service van" loading="lazy"><figcaption>{ic("van")} Workshops on Wheels</figcaption></figure>
<div class="acts hww-acts"><a class="pill-btn o" href="{TEL}">{ic("phone")} Call {PHONE}</a><a class="pill-btn n" href="#hero-quote">Book A Repair {ic("arrow")}</a></div></div></section>''' + v2_stats() + v2_why() + v2_steps() + cta_band()
    page('about.html','About Us | 30+ Years of Appliance Repairs in Canberra | Fyshwick Appliances Repair',
         'Meet Bill and the team at Fyshwick Appliances Repair: experienced, mobile appliance technicians serving Canberra homes and businesses for over 30 years.',
         body,'about.html',[crumb_schema([('About Us','about.html')])])

def services():
    body = page_hero('Appliance repair services in Canberra','In-home repairs for all major household appliances and brands, with upfront quotes and a service warranty.',[('Our Services',None)], IMG+'2025/08/service-3.jpg')
    body += f'<section class="svc-tiles-sec svc-tiles-page">{service_cards()}</section>'
    body += f'<section class="section brands-sec"><div class="wrap"><div class="sec-head center reveal"><span class="eyebrow">Brands</span><h2>We repair all major brands</h2><p>Including, but not limited to:</p></div><div class="svc-logos">{brands_strip()}</div></div></section>'
    body += v2_steps() + cta_band()
    page('services.html','Appliance Repair Services Canberra | Fridge, Washer, Dryer, Oven | Fyshwick Appliances Repair',
         'Mobile repairs for fridges, freezers, washing machines, dryers, dishwashers and ovens across Canberra. All major brands. Upfront quotes. Call 0401 756 670.',
         body,'services.html',[crumb_schema([('Our Services','services.html')])])

def sv_acts():
    return f'<div class="sv-acts rv"><a class="pill-btn o" href="{TEL}">{ic("phone")} Call {PHONE}</a><a class="pill-btn n" href="#hero-quote">Book A Repair {ic("arrow")}</a></div>'

def service_sections(s):
    """Service page main content in the homepage (v2) design, with CTAs after each section."""
    sh = s['short'].title()
    probs = ''.join(f'<div class="sv-card rv"><i>{ic("alert")}</i><span><b>{t}</b><small>{d}</small></span></div>' for t, d in s['problems'])
    offered = ''.join(f'<li class="rv"><i>{ic("check")}</i>{o}</li>' for o in s['offered'])
    intro = f'''<section class="v-hww px"><div class="hww-grid">
<div class="hww-copy rv"><span class="kick">{sh} repairs</span><h2 class="mid">Expert {sh} Repairs<br><em>At Your Door</em></h2>
<p style="margin-top:16px">{s["intro"]}</p></div>
<figure class="hww-media rv"><img src="{s["img"]}" alt="{sh} repair in a Canberra home by Fyshwick Appliances Repair" loading="lazy"><figcaption>{ic("van")} We Come to You, Canberra-Wide</figcaption></figure>
<div class="acts hww-acts"><a class="pill-btn o" href="{TEL}">{ic("phone")} Call {PHONE}</a><a class="pill-btn n" href="#hero-quote">Book A Repair {ic("arrow")}</a></div></div></section>'''
    problems = f'''<section class="sv-sec px"><span class="kick rv">Common problems</span><h2 class="mid rv">Common {sh} Problems <em>We Fix</em></h2><p class="lead rv">If your {sh.lower()} is playing up, chances are we have fixed the same fault many times before. These are the issues Canberra households call us about most.</p>
<div class="sv-grid">{probs}</div>{sv_acts()}</section>'''
    services = f'''<section class="sv-sec dark px"><span class="kick rv">What we do</span><h2 class="mid rv">{sh} Repair <em>Services</em></h2><p class="lead rv">Our technicians carry the tools and common parts to handle most {sh.lower()} repairs on the spot, usually in a single visit.</p>
<ul class="sv-list">{offered}</ul>{sv_acts()}</section>'''
    brands = f'''<section class="sv-sec px"><span class="kick rv">Brands</span><h2 class="mid rv">We Repair All Major <em>{sh} Brands</em></h2>
<p class="lead rv">We service every major {sh.lower()} brand sold in Australia, including:</p><div class="svc-logos rv">{brands_strip()}</div>{sv_acts()}</section>'''
    why = v2_why()
    why = why[:why.rfind('</section>')] + sv_acts() + '</section>'
    return intro + problems + services + brands + why

def service_page(s):
    probs = ''.join(f'<div class="problem reveal"><span class="ic">{ic("alert")}</span><div><b>{t}</b><span>{d}</span></div></div>' for t,d in s['problems'])
    offered = ''.join(f'<li>{tick()}{o}</li>' for o in s['offered'])
    faqs = s['faqs'] + [GENERAL_FAQS[0], GENERAL_FAQS[2]]
    others = ''.join(f'<li><a href="{o["slug"]}.html">{o["name"]} <span>→</span></a></li>' for o in SERVICES if o['slug'] != s['slug'])
    main = f'''<div class="svc-main">
<div class="reveal"><div class="lead-img"><img src="{s["img"]}" alt="{s["short"]} repair in a Canberra home by Fyshwick Appliances Repair" loading="eager"></div>
<h2 style="margin-top:36px">Expert {s["short"].lower()} repairs at your door</h2><p>{s["intro"]}</p></div>
<div><h2 class="reveal">Common {s["short"].lower()} problems we fix</h2><div class="problems">{probs}</div></div>
<div class="reveal"><h2>{s["short"]} repair services</h2><ul class="svc-list">{offered}</ul></div>
<div class="reveal"><h2>Brands we service</h2><p style="margin-bottom:18px">We repair all major {s["short"].lower()} brands sold in Australia, including:</p><div class="brands">{"".join(f"<span>{b}</span>" for b in BRANDS[:10])}</div></div>
<div class="reveal"><h2>Why Canberra chooses us</h2><ul class="checks"><li>{tick()}30+ years of repair experience</li><li>{tick()}We come to you, Canberra-wide</li><li>{tick()}Upfront quotes, no hidden fees</li><li>{tick()}Service warranty on repairs</li><li>{tick()}Same &amp; next-day bookings (when available)</li><li>{tick()}Parts carried for faster fixes</li></ul></div>
</div>'''
    side = f'''<aside class="side-card"><h3>Need a {s["short"].lower()} repair?</h3><p>Talk to an experienced technician now. We\'ll give you an honest assessment and an upfront quote.</p><a class="btn btn-primary" href="{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn btn-ghost" href="#quote">Request a Quote</a><p style="margin:18px 0 0;font-size:.85rem">{HOURS}</p><ul class="other-svcs">{others}</ul></aside>'''
    body = page_hero(s['h1'], s['blurb'], [('Our Services','services.html'),(s['name'],None)], s['img'])
    body += service_sections(s)
    
    body += fq_section(faqs)
    
    svc_schema = {"@context":"https://schema.org","@type":"Service","serviceType":s['name'],"name":s['h1'],"description":s['intro'],
                  "provider":{"@type":"LocalBusiness","name":"Fyshwick Appliances Repair","telephone":"+61401756670","url":BASE_URL},
                  "areaServed":{"@type":"City","name":"Canberra"}}
    page(s['slug']+'.html', f'{s["name"]} Canberra | Mobile {s["short"]} Repair | Fyshwick Appliances Repair',
         f'{s["short"]} repairs at your home across Canberra. {s["problems"][0][0]}, {s["problems"][1][0].lower()} and more. 30+ years experience, all major brands, upfront quotes. Call {PHONE}.',
         body,'services.html',[svc_schema, faq_schema(faqs), crumb_schema([('Our Services','services.html'),(s['name'],s['slug']+'.html')])], s['img'])

def areas():
    cards = ''.join(f'<div class="district reveal"><h3>{n}</h3><p>{d}</p><div class="tags">{"".join(f"<span>{x}</span>" for x in subs)}</div></div>' for n,d,subs in DISTRICTS)
    body = page_hero('Appliance repairs in every corner of Canberra','We\'re a fully mobile service. Wherever you are in the ACT, our technicians come to you.',[('Service Areas',None)])
    body += f'<section class="section alt"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Where we work</span><h2>Canberra districts we cover</h2><p>Don\'t see your suburb? We almost certainly still cover it. Call {PHONE} to check.</p></div><div class="districts">{cards}</div></div></section>'
    body += f'''<section class="section"><div class="wrap grid-2"><div class="reveal"><span class="eyebrow">Mobile service</span><h2>Why mobile repairs make sense</h2><p style="margin-top:16px">Large appliances are heavy, awkward and often plumbed in. Rather than you organising a trailer, we bring the tools and parts to your home, diagnose the fault where the appliance lives and fix it on the spot whenever possible.</p><ul class="checks" style="grid-template-columns:1fr"><li>{tick()}No need to disconnect or transport your appliance</li><li>{tick()}Most repairs completed in one visit</li><li>{tick()}Ideal for tenants, landlords and property managers</li></ul><a class="btn btn-primary" href="{TEL}">{ic("phone")} Call {PHONE}</a></div><div class="map-card reveal"><iframe title="Map of Canberra" loading="lazy" src="https://maps.google.com/maps?q=Canberra%20ACT&z=10&output=embed"></iframe></div></div></section>'''
    body += cta_band()
    page('service-areas.html','Service Areas | Appliance Repairs Across Canberra Suburbs | Fyshwick Appliances Repair',
         'Mobile appliance repairs across all Canberra districts: Inner South, Inner North, Belconnen, Gungahlin, Woden, Weston Creek, Tuggeranong & Molonglo.',
         body,'service-areas.html',[crumb_schema([('Service Areas','service-areas.html')])])

def reviews():
    body = page_hero('What our customers say','Canberra households have trusted us with their appliances for over 30 years. Here\'s what some of them have to say.',[('Reviews',None)])
    body += cta_band('Ready to join our happy customers?')
    page('reviews.html','Customer Reviews | Fyshwick Appliances Repair Canberra',
         'Read reviews from Canberra customers of Fyshwick Appliances Repair: reliable, honest, in-home appliance repairs.',
         body,'reviews.html',[crumb_schema([('Reviews','reviews.html')])])

def faqs():
    body = page_hero('Frequently asked questions','Everything you need to know about booking an appliance repair with us.',[('FAQs',None)])
    body += fq_section(GENERAL_FAQS) + cta_band('Still have a question?','Give us a call. We\'re happy to help.')
    page('faqs.html','FAQs | Appliance Repair Costs, Warranty & Booking | Fyshwick Appliances Repair',
         'Answers to common questions about appliance repair costs, availability, warranty, brands serviced, areas covered and booking with Fyshwick Appliances Repair in Canberra.',
         body,'faqs.html',[faq_schema(GENERAL_FAQS), crumb_schema([('FAQs','faqs.html')])])

def contact():
    body = page_hero('Contact us','Call for the fastest response, or request a quote online. We\'ll get back to you within one business day.',[('Contact',None)], ctas=False); body = v2_contact()
    
    page('contact.html','Contact Us | Request an Appliance Repair Quote | Fyshwick Appliances Repair',
         'Contact Fyshwick Appliances Repair on 0401 756 670 or request a quote online for mobile appliance repairs anywhere in Canberra.',
         body,'contact.html',[crumb_schema([('Contact','contact.html')])])

def notfound():
    body = page_hero('Page not found','Sorry, we couldn\'t find that page. Try one of our services below or give us a call.',[('404',None)], reviews=False)
    body += f'<section class="section alt"><div class="wrap">{service_cards()}</div></section>'
    page('404.html','Page not found | Fyshwick Appliances Repair', 'Page not found.', body)

def extras():
    pages = ['index.html','about.html','services.html'] + [s['slug']+'.html' for s in SERVICES] + ['service-areas.html','reviews.html','faqs.html','contact.html']
    urls = ''.join(f'<url><loc>{BASE_URL}{"" if p=="index.html" else p}</loc></url>' for p in pages)
    open(os.path.join(OUT,'sitemap.xml'),'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE_URL}sitemap.xml\n')
    open(os.path.join(OUT,'.nojekyll'),'w').write('')

def home_v2():
    """Interactive homepage, published at /home-v2 (home-v2.html)."""
    hero_img = 'assets/img/uOUoaDU29DbxGO_lNDZZSe5CHzKwHBsIkRQpsD5ua2x8GqMYUSlGMY889BoUh432BZ7d2ydlYmmFlBTncFsBqBYvKPtmR6OjinNtBRiJaJeoHtKzwVSltOeXH-4wA9HCgY192qM5wDeyiwuymtBPGzhwjN7tWUkspaz5JFSDZZBX8TCn8GSq4xupJjwC1FDV.jfif'
    logo = IMG + '2024/07/logo-v1-removebg-preview.png'
    words = lambda t: ' '.join(f'<span class="w"><span style="transition-delay:{i * 70}ms">{w}</span></span>' for i, w in enumerate(t.split()))
    # problem picker: two problems per service
    pills_l, pills_r, cards = [], [], []
    for k, s in enumerate(SERVICES):
        cards.append(f'<div class="pb-card" data-card="{s["slug"]}"><div class="im"><img src="{s["img"]}" alt="{s["short"]} repair in a Canberra home" loading="lazy"></div><div class="tx"><small></small><h3>{s["name"]}</h3><p class="pd"></p><a href="{s["slug"]}.html">How We Fix It {ic("arrow")}</a></div></div>')
        for j, (t, d) in enumerate(s['problems'][:2]):
            pill = f'<button class="pb-pill" type="button" data-card="{s["slug"]}" data-title="{html.escape(t)}" data-desc="{html.escape(d)}" aria-pressed="false"><i>{ic(s["icon"])}</i>{html.escape(t)}</button>'
            (pills_l if k < 3 else pills_r).append(pill)
    suburbs = sorted({x for d in DISTRICTS for x in d[2]} | {'Canberra'})
    half = len(suburbs) // 2
    row = lambda xs: ''.join(f'<button type="button">{x}</button>' for x in xs) * 2
    hs_cards = ''.join(f'<a class="mo-t" href="{s["slug"]}.html"><img src="{s["img"]}" alt="{s["short"]} repair by Fyshwick Appliances Repair" loading="lazy"><div class="mo-o"><span class="mo-ic">{ic(s["icon"])}</span><h3>{s["name"]}</h3><p>{s["blurb"]}</p><span class="mo-go">Learn More {ic("arrow")}</span></div></a>' for s in SERVICES)
    allrev = [(n, f'{s}, ACT', 0, t, False) for n, s, t in REVIEWS]
    for n, meta, st, t in GREVIEWS:
        allrev.insert(1, (n, f'Google review · {meta}', st, t, True))
    cols = ['var(--orange)', '#4f6fa8', 'var(--navy)', '#3a7d5c']
    def rq():
        out = []
        for i, (n, m, st, t, g) in enumerate(allrev):
            gmark = f'<span class="rq-g" title="Google review">{GLOGO}</span>' if g else ''
            out.append(f'<article class="rq"><div class="rq-stars" role="img" aria-label="5 out of 5 stars">{ic("star") * 5}</div><blockquote>&ldquo;{html.escape(t)}&rdquo;</blockquote><footer>{avatar(n, "rq-av", cols[i % 4])}<span><b>{n}</b><small>{m}</small></span>{gmark}</footer></article>')
        return ''.join(out)
    slides = f'<div class="rq-set">{rq()}</div><div class="rq-set" aria-hidden="true">{rq()}</div>'
    opts = ''.join(f'<option>{s["name"]}</option>' for s in SERVICES) + '<option>Other appliance</option>'
    fq_items = ''.join(f'<details class="fq" name="fq"{" open" if i == 0 else ""}><summary>{q}<span class="fq-x" aria-hidden="true"></span></summary><div class="fq-a">{"".join(f"<p>{x}</p>" for x in (a if isinstance(a, list) else [a]))}</div></details>' for i, (q, a) in enumerate(GENERAL_FAQS[:6]))
    steps = [('Tell us what\'s wrong', 'Call or send a quick quote request with the appliance, brand and what it\'s doing. Photos help.'),
             ('Get an honest quote', 'We diagnose the fault and give you a clear, upfront price before any work starts. No hidden fees.'),
             ('We come to you', 'Pick a time that suits. Same-day and next-day visits are often available across Canberra.'),
             ('Fixed, tested, warrantied', 'We repair and test your appliance on-site, clean up after ourselves and back the work with a service warranty.')]
    hammer = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="29" y="22" width="6" height="38" rx="3" fill="#8a5a33"/><rect x="29" y="44" width="6" height="16" rx="3" fill="#142D46"/><path d="M14 10h30l8 6v8H14a4 4 0 0 1-4-4v-6a4 4 0 0 1 4-4z" fill="#F28C28"/><path d="M44 10l8 6v8h-8z" fill="#d9761a"/></svg>'
    step_ic = ['phone', 'tag', 'van', 'check']
    steps_html = ''.join(f'<div class="hw-c hw-c{i + 1}"><span class="hw-n">{i + 1}</span><div class="hw-b"><span class="hw-ic">{ic(step_ic[i])}</span><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(steps))
    why = [('wrench', 'Professional Technicians', 'Our experienced, certified technicians deliver expert repairs with attention to detail.'),
           ('award', 'Competitive Services', 'High-quality repairs at fair prices, with no hidden fees and no surprises.'),
           ('clock', 'Fast Turnaround', 'We aim to complete most repairs on the spot, minimising downtime for your appliances.'),
           ('home', 'Trustworthy', 'We show up on time, communicate clearly, and treat your home with respect.'),
           ('shield', 'Warranty on Repairs', 'All work is backed by a service warranty for your peace of mind.'),
           ('tag', 'Flexible Pricing', 'We offer transparent, flexible pricing options to suit your needs and budget.')]
    why_items = [f'<button class="wy-item" type="button" aria-expanded="false"><i>{ic(k)}</i><span><b>{t}</b><small>{d}</small></span></button>' for k, t, d in why]
    why_l, why_r = ''.join(why_items[:3]), ''.join(why_items[3:])
    logos = [('fisher-paykel', 'Fisher & Paykel'), ('westinghouse', 'Westinghouse'), ('electrolux', 'Electrolux'), ('samsung', 'Samsung'), ('bosch', 'Bosch'), ('lg', 'LG'), ('miele', 'Miele'), ('siemens', 'Siemens'), ('asko', 'Asko'), ('whirlpool', 'Whirlpool'), ('panasonic', 'Panasonic'), ('technika', 'Technika')]
    logo_set = ''.join(f'<span class="bl bl-{k}" role="img" aria-label="{n}"></span>' for k, n in logos)
    brands_html = f'<div class="hb-set">{logo_set}</div><div class="hb-set" aria-hidden="true">{logo_set}</div>'
    body = f'''<div class="v-progress" aria-hidden="true"></div>
<div class="topbar v-top px"><span>{ic("pin")} Mobile service Canberra-wide, ACT</span><span class="hide-sm">{ic("clock")} {HOURS} &nbsp;·&nbsp; <a href="mailto:{EMAIL}">{EMAIL}</a></span></div><header class="v-nav px"><a class="logo" href="index.html" aria-label="Fyshwick Appliances Repair"><img src="{logo}" alt="Fyshwick Appliances Repair" width="204" height="57"></a>
<ul class="v-links"><li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li><li class="dd"><a href="services.html">Services</a><ul class="v-sub">{"".join(f'<li><a href="{x["slug"]}.html">{x["name"]}</a></li>' for x in SERVICES)}</ul></li><li><a href="faqs.html">FAQ</a></li><li><a href="gallery.html">Gallery</a></li><li><a href="blog.html">Blog</a></li><li><a href="contact.html">Contact</a></li></ul>
<div class="v-nav-cta"><a class="head-phone" href="{TEL}"><span class="ic">{ic("phone")}</span><span class="txt"><small>Call us today</small>{PHONE}</span></a><a class="pill-btn o mag" href="#hero-quote">Book A Repair {ic("arrow")}</a><button class="v-burger" aria-label="Menu">{ic("menu")}</button></div></header>
<main>
<section class="v-hero px">
<div class="hx-bg" aria-hidden="true"><div class="hx-grid"></div>
<svg class="hx-i hx-fridge" viewBox="0 0 124 214"><g fill="none" stroke="#142D46" stroke-opacity=".11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="120" height="210" rx="14"/><path d="M2 80h120M20 28v30M20 106v40"/></g></svg>
<svg class="hx-i hx-wrench" viewBox="0 0 100 100"><g fill="none" stroke="#F28C28" stroke-opacity=".35" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path transform="translate(50 50) rotate(-35) translate(-48 -48) scale(4)" d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/></g></svg>
<svg class="hx-i hx-gears" viewBox="0 0 130 110"><g fill="none" stroke="#F28C28" stroke-opacity=".35" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path transform="translate(48 58)" d="M32.0 0.0 L39.5 6.3 L38.0 12.4 L28.5 14.5 L25.9 18.8 L28.3 28.3 L23.5 32.4 L14.5 28.5 L9.9 30.4 L6.3 39.5 L0.0 40.0 L-5.0 31.6 L-9.9 30.4 L-18.2 35.6 L-23.5 32.4 L-22.6 22.6 L-25.9 18.8 L-35.6 18.2 L-38.0 12.4 L-31.6 5.0 L-32.0 0.0 L-39.5 -6.3 L-38.0 -12.4 L-28.5 -14.5 L-25.9 -18.8 L-28.3 -28.3 L-23.5 -32.4 L-14.5 -28.5 L-9.9 -30.4 L-6.3 -39.5 L-0.0 -40.0 L5.0 -31.6 L9.9 -30.4 L18.2 -35.6 L23.5 -32.4 L22.6 -22.6 L25.9 -18.8 L35.6 -18.2 L38.0 -12.4 L31.6 -5.0Z"/><circle cx="48" cy="58" r="12"/><path transform="translate(100 26)" d="M17.0 0.0 L21.6 4.3 L20.3 8.4 L14.1 9.4 L12.0 12.0 L12.2 18.3 L8.4 20.3 L3.3 16.7 L0.0 17.0 L-4.3 21.6 L-8.4 20.3 L-9.4 14.1 L-12.0 12.0 L-18.3 12.2 L-20.3 8.4 L-16.7 3.3 L-17.0 0.0 L-21.6 -4.3 L-20.3 -8.4 L-14.1 -9.4 L-12.0 -12.0 L-12.2 -18.3 L-8.4 -20.3 L-3.3 -16.7 L-0.0 -17.0 L4.3 -21.6 L8.4 -20.3 L9.4 -14.1 L12.0 -12.0 L18.3 -12.2 L20.3 -8.4 L16.7 -3.3Z" stroke-opacity=".25"/><circle cx="100" cy="26" r="6" stroke-opacity=".25"/></g></svg>
<svg class="hx-i hx-washer" viewBox="0 0 194 224"><g fill="none" stroke="#142D46" stroke-opacity=".11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="190" height="220" rx="18"/><path d="M2 48h190"/><circle cx="30" cy="25" r="7"/><circle cx="54" cy="25" r="7"/><rect x="122" y="17" width="50" height="16" rx="6"/><circle cx="97" cy="137" r="62"/><circle cx="97" cy="137" r="44"/><path d="M70 122c12-10 30-10 42 2"/></g></svg>
<svg class="hx-i hx-oven" viewBox="0 0 204 194"><g fill="none" stroke="#142D46" stroke-opacity=".11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="200" height="190" rx="16"/><path d="M2 46h200"/><circle cx="32" cy="24" r="7"/><circle cx="60" cy="24" r="7"/><circle cx="88" cy="24" r="7"/><rect x="30" y="72" width="144" height="92" rx="10"/><path d="M62 92h80"/></g></svg>
<svg class="hx-i hx-tools" viewBox="0 0 420 120"><g fill="none" stroke="#142D46" stroke-opacity=".11" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(10 70) rotate(-10)"><path d="M0 0h86l14 10v12l-14 10H0z"/><path d="M100 16h120"/><path d="M220 16l18-6v12z"/></g><path d="M250 40c40-30 80 40 120 10" stroke-dasharray="2 10"/><g transform="translate(386 40)"><rect x="-14" y="-6" width="28" height="30" rx="6"/><path d="M-6-6v-14M6-6v-14"/></g></g></svg>
</div>
<div class="hx-l"><span class="tag"><b>30+ YEARS</b> Mobile appliance repairs · Canberra</span>
<h1><span class="l1">Broken Appliance?</span><br><em>We Fix It At Your Place.</em></h1>
<p class="lead">Fridges, washing machines, dryers, dishwashers and ovens repaired in your home by technicians with over 30 years of experience. Upfront quotes and a service warranty on every job.</p>
<div class="acts"><a class="pill-btn o" href="{TEL}">{ic("phone")} Call {PHONE}</a><a class="pill-btn n" href="#hero-quote">Book A Repair {ic("arrow")}</a></div>
<div class="hb"><small>We repair all major brands</small><div class="hb-vp"><div class="hb-track">{brands_html}</div></div></div>
</div>
<div class="hf-wrap">
<span class="hf-dots" aria-hidden="true"></span>
<div class="v-form v-hform" id="hero-quote">
<div class="hf-head"><span class="hf-ic"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 5.5a6 6 0 0 0-7.6 7.7L4.6 20.5a2.6 2.6 0 0 0 3.7 3.7l7.3-7.3a6 6 0 0 0 7.7-7.6l-3.6 3.6-3.1-.6-.6-3.1z"/><path d="m6 4 3.5 3.5-1.5 1.5L4.5 5.5z"/><path d="m9 8.5 8 8"/><path d="m18.5 18 5.5 5.5a2 2 0 0 1-2.8 2.8L15.7 20.8"/></svg></span><div><span class="hf-t">Book A Repair</span><small>We'll get back to you within one business day</small></div></div>
<form class="v-q" novalidate>
<fieldset class="hf-apps full"><legend>Which appliance? <span class="hf-hint">Tap one to start</span></legend><div class="hf-grid">{"".join(f'<label class="hf-app"><input type="radio" name="appliance" value="{x["name"]}" required><span>{ic(x["icon"])}<b>{x["short"].replace("Washing machine", "Washer")}</b></span></label>' for x in SERVICES)}<span class="hf-pointer" aria-hidden="true"><span class="hf-tap"></span><svg viewBox="0 0 32 32"><path d="M12 3.5a2.5 2.5 0 0 1 5 0V13l1.2-.3a2.4 2.4 0 0 1 2.9 1.6l.1.4 1-.2a2.4 2.4 0 0 1 2.9 2v.3l.6-.1a2.3 2.3 0 0 1 2.7 2.3v4.8a8.5 8.5 0 0 1-8.5 8.2h-2.2a8.5 8.5 0 0 1-6.9-3.6l-5.1-7.2a2.4 2.4 0 0 1 3.6-3.1L12 21z" fill="#fff" stroke="#142D46" stroke-width="1.8" stroke-linejoin="round"/></svg></span></div></fieldset>
<div><label for="hq-name">Your name</label><input id="hq-name" name="name" autocomplete="name" required></div>
<div><label for="hq-phone">Phone</label><input id="hq-phone" name="phone" type="tel" autocomplete="tel" required></div>
<div><label for="hq-sub">Suburb</label><input id="hq-sub" name="suburb" autocomplete="address-level2" placeholder="e.g. Kingston" required></div>
<div><label for="hq-msg">What's it doing?</label><input id="hq-msg" name="message" placeholder="e.g. Not cooling"></div>
<div class="full"><button class="pill-btn o" type="submit">{ic("wrench")} Book My Repair</button></div>
<p class="ok full" role="status">Thanks! Your email app should open with your details ready to send.</p>
</form><p class="hf-foot">{ic("phone")} Prefer to talk? <a href="{TEL}">{PHONE}</a></p></div>
</div>
</section>

<section class="v-rev" id="reviews">
<div class="rv-head2 px"><span class="kick rv">Customer reviews</span><h2 class="mid rv">Stories from<br>Canberra homes.</h2></div>
<div class="rq-marquee"><div class="rq-track">{slides}</div></div>
</section>

<section class="v-stats px"><div class="st-bg" aria-hidden="true"><svg class="st-net st-cl" viewBox="0 0 300 160"><path class="nb" d="M0 40 H130 L170 80 H260"/><path class="nf" d="M0 40 H130 L170 80 H260"/><circle class="nd" cx="260" cy="80" r="5"/><circle class="nc" cx="260" cy="80" r="4"/></svg><svg class="st-net st-cr" viewBox="0 0 300 160"><path class="nb" d="M300 120 H170 L130 80 H40"/><path class="nf" d="M300 120 H170 L130 80 H40" style="animation-delay:-3s"/><circle class="nd" cx="40" cy="80" r="5" style="animation-delay:-1.3s"/><circle class="nc" cx="40" cy="80" r="4"/></svg><svg class="st-t t1" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="m15 12-8.4 8.4a1.5 1.5 0 1 1-3-3L12 9"/><path d="m18 15 4-4"/><path d="m21.5 11.5-1.9-1.9a2 2 0 0 1-.6-1.4V7l-2.3-2.3a6 6 0 0 0-4.2-1.7L9 3l.9.8A6.2 6.2 0 0 1 12 8.4V10l2 2h1.2a2 2 0 0 1 1.4.6l1.9 1.9"/></g></svg><svg class="st-t t2" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="2" width="14" height="20" rx="2.5"/><rect x="7.5" y="4.5" width="9" height="5" rx="1"/><circle cx="12" cy="15" r="3.2"/><path d="M12 15l1.8-1.8M8 20h.01M16 20h.01"/></g></svg><svg class="st-t t3" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 3.5l6 6-2.5 2.5-6-6z"/><path d="M12 6l-6.5 6.5 6 6L18 12"/><path d="M5.5 12.5 2 21l8.5-3.5"/></g></svg><svg class="st-t t4" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/></g></svg><svg class="st-t t5" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3c-2 3-2 6 0 8l2 2"/><path d="M15 3c2 3 2 6 0 8l-2 2"/><path d="M11 13l-5 8M13 13l5 8"/><circle cx="12" cy="12.5" r="1.2"/></g></svg><svg class="st-t t6" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20.0 12.0 L21.9 13.6 L21.5 15.1 L19.1 15.6 L18.5 16.7 L19.1 19.1 L17.9 20.1 L15.6 19.1 L14.5 19.6 L13.6 21.9 L12.0 22.0 L10.7 19.9 L9.5 19.6 L7.5 20.9 L6.1 20.1 L6.3 17.7 L5.5 16.7 L3.1 16.5 L2.5 15.1 L4.1 13.3 L4.0 12.0 L2.1 10.4 L2.5 8.9 L4.9 8.4 L5.5 7.3 L4.9 4.9 L6.1 3.9 L8.4 4.9 L9.5 4.4 L10.4 2.1 L12.0 2.0 L13.3 4.1 L14.5 4.4 L16.5 3.1 L17.9 3.9 L17.7 6.3 L18.5 7.3 L20.9 7.5 L21.5 8.9 L19.9 10.7Z"/><circle cx="12" cy="12" r="3.5"/></g></svg><svg class="st-t t7" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22v-5M9 8V2M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8z"/></g></svg><svg class="st-t t8" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5l8.2 4.75v9.5L12 21.5l-8.2-4.75v-9.5z"/><circle cx="12" cy="12" r="3.5"/></g></svg></div>
<div class="st-grid">
<div class="st rv"><b><span>1,250</span><em>+</em></b><span>Completed projects</span></div>
<div class="st rv"><b><span>8,000</span><em>+</em></b><span>Happy clients</span></div>
<div class="st rv"><b><span>3</span><em>+</em></b><span>Expert team</span></div>
<div class="st rv"><b><span>1,958</span><em>+</em></b><span>Dryers fixed</span></div>
</div></section>

<section class="v-why px" id="why-us">
<span class="kick rv">Why choose us</span>
<h2 class="mid rv">Great reasons to hire us.</h2>
<p class="lead rv">Here's what you can expect every time we come to your door.</p>
<div class="wy-stage">
<div class="wy-col l">{why_l}</div>
<div class="wy-mid rv"><span class="wy-ring" aria-hidden="true"></span><img class="wy-man" src="{IMG}2024/07/why_2.png" alt="Fyshwick Appliances Repair technician in uniform" loading="lazy"><figure class="wy-van"><img src="{IMG}2025/08/appliances-repairs.jpg" alt="Fyshwick Appliances Repair branded service van" loading="lazy"><figcaption>{ic("van")} Fully Equipped Service Vans</figcaption></figure><span class="wy-badge"><b>30+</b>Years Experience</span></div>
<div class="wy-col r">{why_r}</div>
</div></section>

<section class="v-hs" id="services"><div class="hs-sticky">
<div class="hs-head px"><div><span class="kick">Our services</span><h2 class="mid">Six appliances. One phone call.</h2><p class="hs-lead">From the fridge in your kitchen to the dryer in your laundry, our technicians come to you with the tools and parts to fix it on the spot. Upfront quotes, all major brands, and a service warranty on every repair.</p></div><div class="hs-bar" aria-hidden="true"><span></span></div></div>
<div class="hs-track mo-g">{hs_cards}</div>
</div></section>

<section class="v-steps px" id="how">
<div class="hw-head"><span class="kick">How it works</span><h2 class="mid">From broken to fixed in four steps.</h2><p class="lead">No hauling appliances anywhere. We bring the workshop to your kitchen or laundry.</p></div>
<div class="hw-wrap"><div class="hw-track" aria-hidden="true"><span class="hw-fill"></span><span class="hw-tool">{hammer}<i class="hw-spark"></i></span></div><div class="hw-grid">{steps_html}</div></div>
</section>

<section class="v-areas" id="areas">
<div class="px ar-grid"><div class="ar-l"><span class="kick rv">Service areas</span><h2 class="mid rv">Do we come to you? Almost certainly.</h2>
<p class="lead rv">We're based in Fyshwick and visit homes in every Canberra district. Type your suburb below or tap a pin on the map.</p>
<form class="ar-check rv" role="search"><label for="ar-in" class="sr" style="position:absolute;left:-9999px">Your suburb</label><input id="ar-in" list="ar-list" placeholder="Type your suburb, e.g. Belconnen" autocomplete="address-level2"><datalist id="ar-list">{"".join(f"<option value='{x}'>" for x in suburbs)}</datalist><button class="pill-btn n" type="submit">Check</button></form>
<div class="ar-out" role="status" aria-live="polite"></div></div>
<div class="ar-map-wrap rv"><div id="ar-map" class="ar-map" role="region" aria-label="Map of Canberra suburbs we service"></div><div class="ar-legend"><span><i class="lg-hq"></i>Our base, Fyshwick</span><span><i class="lg-pin"></i>Suburbs we visit · tap a pin</span></div></div></div>
<div class="ar-rows"><div class="ar-row">{row(suburbs[:half])}</div><div class="ar-row rev">{row(suburbs[half:])}</div></div>
</section>

<section class="v-faq px" id="faq">
<div class="fq-l rv"><span class="kick">FAQs</span><h2 class="mid">Questions before you book.</h2><p class="lead">Short answers to what Canberra homeowners usually ask first. Anything else, just give us a call.</p>
<div class="fq-cta"><span class="fq-av">{ic("wrench")}</span><b>Still wondering about something?</b><a class="pill-btn o" href="{TEL}">Call Us {ic("arrow")}</a></div></div>
<div class="fq-r">{fq_items}</div>
</section>

{gallery_section()}

<section class="v-ct px" id="quote">
<div class="ct-card rv">
<div class="ct-l"><span class="kick">Get a quote</span><h2>Appliance playing up? Let\'s get it fixed.</h2><p>Call for the fastest response, or send a few details and we\'ll get back to you within one business day with a time and an upfront quote.</p>
<ul class="ct-list"><li><span class="ct-li-ic">{ic("phone")}</span><div><small>Call us</small><a href="{TEL}">{PHONE}</a></div></li><li><span class="ct-li-ic">{ic("mail")}</span><div><small>Email</small><a href="mailto:{EMAIL}" class="ct-em">{EMAIL}</a></div></li><li><span class="ct-li-ic">{ic("clock")}</span><div><small>Hours</small><span>{HOURS}</span></div></li></ul></div>
<div class="ct-r"><div class="v-form v-hform ct-f" id="contact-quote">
<div class="hf-head"><span class="hf-ic"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 5.5a6 6 0 0 0-7.6 7.7L4.6 20.5a2.6 2.6 0 0 0 3.7 3.7l7.3-7.3a6 6 0 0 0 7.7-7.6l-3.6 3.6-3.1-.6-.6-3.1z"/><path d="m6 4 3.5 3.5-1.5 1.5L4.5 5.5z"/><path d="m9 8.5 8 8"/><path d="m18.5 18 5.5 5.5a2 2 0 0 1-2.8 2.8L15.7 20.8"/></svg></span><div><span class="hf-t">Book A Repair</span><small>We'll get back to you within one business day</small></div></div>
<form class="v-q" novalidate>
<fieldset class="hf-apps full"><legend>Which appliance? <span class="hf-hint">Tap one to start</span></legend><div class="hf-grid">{"".join(f'<label class="hf-app"><input type="radio" name="appliance" value="{x["name"]}" required><span>{ic(x["icon"])}<b>{x["short"].replace("Washing machine", "Washer")}</b></span></label>' for x in SERVICES)}<span class="hf-pointer" aria-hidden="true"><span class="hf-tap"></span><svg viewBox="0 0 32 32"><path d="M12 3.5a2.5 2.5 0 0 1 5 0V13l1.2-.3a2.4 2.4 0 0 1 2.9 1.6l.1.4 1-.2a2.4 2.4 0 0 1 2.9 2v.3l.6-.1a2.3 2.3 0 0 1 2.7 2.3v4.8a8.5 8.5 0 0 1-8.5 8.2h-2.2a8.5 8.5 0 0 1-6.9-3.6l-5.1-7.2a2.4 2.4 0 0 1 3.6-3.1L12 21z" fill="#fff" stroke="#142D46" stroke-width="1.8" stroke-linejoin="round"/></svg></span></div></fieldset>
<div><label for="cq-name">Your name</label><input id="cq-name" name="name" autocomplete="name" required></div>
<div><label for="cq-phone">Phone</label><input id="cq-phone" name="phone" type="tel" autocomplete="tel" required></div>
<div><label for="cq-sub">Suburb</label><input id="cq-sub" name="suburb" autocomplete="address-level2" placeholder="e.g. Kingston" required></div>
<div><label for="cq-msg">What's it doing?</label><input id="cq-msg" name="message" placeholder="e.g. Not cooling"></div>
<div class="full"><button class="pill-btn o" type="submit">{ic("wrench")} Book My Repair</button></div>
<p class="ok full" role="status">Thanks! Your email app should open with your details ready to send.</p>
</form><p class="hf-foot">{ic("phone")} Prefer to talk? <a href="{TEL}">{PHONE}</a></p></div></div>
</div>
</section>
</main>
<footer class="cf"><div class="cf-wrap px"><div class="cf-grid">
<div><a class="logo" href="index.html"><img class="cf-logo" src="{logo}" alt="Fyshwick Appliances Repair" width="204" height="57"></a>
<p class="cf-about">Fast, reliable and honest mobile appliance repairs across Canberra, backed by over 30 years of experience. We come to your door fully equipped to fix your appliance on-site.</p></div>
<div><h4>Services</h4><ul>{"".join(f'<li><a href="{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)}</ul></div>
<div><h4>Company</h4><ul><li><a href="about.html">About Us</a></li><li><a href="service-areas.html">Service Areas</a></li><li><a href="reviews.html">Customer Reviews</a></li><li><a href="faqs.html">FAQs</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h4>Get in touch</h4><ul class="cf-contact">
<li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
<li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>{ic("clock")}<span>{HOURS}</span></li>
<li>{ic("pin")}<span>Mobile service across all Canberra districts, ACT</span></li></ul></div>
</div>
<div class="cf-bottom"><span>© <span id="yr">2026</span> Fyshwick Appliances Repair. All rights reserved.</span><span>Inner South · Inner North · Belconnen · Gungahlin · Woden · Weston Creek · Tuggeranong · Molonglo</span></div></div></footer>
<button class="to-top" type="button" aria-label="Back to top"><svg class="tt-ring" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="29"/><circle class="tt-prog" cx="32" cy="32" r="29"/></svg><span class="tt-gear" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 15.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7z"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg></span><span class="tt-arrow" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg></span><span class="tt-tip">Back to top</span></button>
<div class="v-call"><a class="pill-btn o" href="{TEL}">{ic("phone")} Call Now</a><a class="pill-btn n" href="#quote">Get a Quote</a></div>
<script>window.FY_SUBURBS={json.dumps(suburbs)};window.FY_GEO={json.dumps(GEO)};</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js" defer></script>
<script src="assets/js/v2.js?v={ASSET_V}"></script>'''
    ld = json.dumps(business_schema(), ensure_ascii=False)
    doc = f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Appliance Repairs Canberra | We Fix It At Your Place | Fyshwick Appliances Repair</title>
<meta name="description" content="Broken appliance? Fyshwick Appliances Repair fixes fridges, washing machines, dryers, dishwashers and ovens in your Canberra home. 30+ years experience. Call 0401 756 670.">
<meta name="robots" content="noindex">
<link rel="canonical" href="{BASE_URL}">
<meta name="theme-color" content="#F4F2EE">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">
<link rel="stylesheet" href="assets/css/v2.css?v={ASSET_V}">
<link rel="stylesheet" href="assets/css/brands.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
{body}
</body>
</html>
'''
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(doc)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    home(); home_v2(); about(); services()
    for s in SERVICES: service_page(s)
    areas(); reviews(); faqs(); contact(); notfound(); extras(); exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'extra_pages.py'), encoding='utf-8').read()); open(os.path.join(OUT, 'home-v2.html'), 'w', encoding='utf-8').write(f'<!DOCTYPE html><html lang="en-AU"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=index.html"><link rel="canonical" href="{BASE_URL}"><title>Fyshwick Appliances Repair</title></head><body><a href="index.html">Go to the homepage</a></body></html>')
    print('built', sorted(os.listdir(OUT)))
