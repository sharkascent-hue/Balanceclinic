#!/usr/bin/env python3
"""Generates every page of the Balance Clinic site from the data below.
Run `python3 build.py` after editing copy, treatments, prices or posts."""
import os, re, html

ROOT = os.path.dirname(os.path.abspath(__file__))
PHONE = "(046) 906 0333"
PHONE_INTL = "+353469060333"          # what a tap on the number dials
EMAIL = "justask@balanceclinic.ie"
SITE = "https://www.balanceclinic.ie"       # the one address search engines should index
TEL = f'<a class="tel" href="tel:{PHONE_INTL}">{PHONE}</a>'
MAIL = f'<a class="tel" href="mailto:{EMAIL}">{EMAIL}</a>'
ADDRESS = "8 Trimgate Street, Townparks, Navan, Co. Meath, C15 DHE9"
MAPS = "https://www.google.com/maps/search/?api=1&query=Balance+Clinic+Spa+Beauty+8+Trimgate+St+Navan"
GOOGLE_REVIEWS = "https://www.google.com/search?q=Balance+Clinic+Spa+Beauty+Navan+reviews"
BOOK_URL = "https://www.phorest.com/salon/balanceclinicandspa"   # the clinic's Phorest online booking
BOOK = f'href="{BOOK_URL}" target="_blank" rel="noopener"'
SOCIAL = [
    ("Instagram", "https://www.instagram.com/balanceclinicspabeauty/", '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r=".6" fill="currentColor"/>'),
    ("Facebook", "https://www.facebook.com/profile.php?id=100063678907606", '<path d="M14 21v-7.5h2.6l.4-3H14V8.6c0-.9.3-1.5 1.6-1.5H17V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H8.3v3H11V21"/>'),
    ("TikTok", "https://www.tiktok.com/@balanceclinicnavan", '<path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.4 2.6 2.2 4.4 5 4.6"/>'),
]
def social(cls="social"):
    links = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="Balance Clinic on {n}"><svg viewBox="0 0 24 24" aria-hidden="true">{svg}</svg></a>' for n, u, svg in SOCIAL)
    return f'<div class="{cls}">{links}</div>'

WEB3FORMS_KEY = "07321e17-9df7-4789-8a05-9bf5989e387a"   # Web3Forms access key: form messages go to the clinic Gmail

ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'
PLAY = '<svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8z"/></svg>'

# ---------------------------------------------------------------- treatments
GROUPS = [
    ("skin", "Skin Treatments", "Medical-grade skin work: CACI facelifts, peels, IPL and microneedling."),
    ("body", "Body Treatments", "Laser, contouring, waxing and massage for the whole body."),
    ("skin-concerns", "Skin Concerns", "Understand what is happening and which treatment answers it."),
    ("beauty", "Beauty Treatments", "Nails, lashes and brows finished to a clinic standard."),
]

T = []
def treatment(**k): T.append(k)
def turl(t): return "laser/index.html" if t["slug"] == "laser-hair-removal" else f"treatments/{t['slug']}.html"

treatment(slug="laser-hair-removal", group="body", title="Laser Hair Removal", em="Laser", img="ph-laser.jpg",
    short="Medical-grade laser for smooth, lasting results on face and body.",
    intro="Medical-grade laser hair removal targets the hair follicle at the root. Over a course of sessions the hair grows back finer and sparser until most areas need only an occasional top-up.",
    body=["Our laser is a medical-grade system operated by trained therapists, with settings chosen for your skin tone and hair type after a patch test.",
          "Hair grows in cycles, so a course is needed to catch each follicle in its active phase. Most clients see a clear reduction after three sessions."],
    benefits=["Face, underarms, bikini, legs, back and chest", "Suitable for most skin types after a patch test", "Sessions take 10 to 60 minutes depending on the area", "No ingrown hairs, no regrowth stubble"],
    steps=[("Consultation and patch test", "We assess your skin and hair, explain the plan and test a small area."), ("Course of sessions", "Typically 6 to 8 sessions spaced 4 to 8 weeks apart."), ("Maintenance", "An occasional top-up keeps the area smooth.")],
    facts=[("Sessions", "6 to 8"), ("Time", "10 to 60 min"), ("Downtime", "None"), ("Patch test", "Required")],
    faqs=[("Does it hurt?", "Most people describe a quick warm flick, like an elastic band. The handpiece cools the skin as it works."), ("Can I shave between sessions?", "Yes. Shave the area 24 hours before each session, but avoid waxing or plucking during your course."), ("How soon will I see results?", "Hair sheds 1 to 3 weeks after each session. Regrowth becomes noticeably finer from the third session.")])

treatment(slug="body-contouring", group="body", title="Body Contouring", em="Contouring", img="ph-contour.jpg",
    short="Venus Legacy radio-frequency to tighten skin and smooth cellulite.",
    intro="Venus Legacy combines multi-polar radio frequency with pulsed electromagnetic fields to warm the deeper layers of skin, stimulate collagen and reduce the look of cellulite. No needles, no downtime.",
    body=["Treatment feels like a warm, deep massage. The applicator glides over the area while the tissue is gently heated to the temperature at which collagen responds.",
          "It is used for the abdomen, thighs, arms, glutes and the face and neck, and it is often combined with skin tightening for a firmer overall result."],
    benefits=["Reduces the appearance of cellulite", "Tightens loose skin after weight change or pregnancy", "Contours abdomen, thighs, arms and glutes", "Comfortable, with no recovery time"],
    steps=[("Consultation", "We map the areas you want to treat and photograph them for progress."), ("Course", "A course of 6 to 8 weekly sessions gives the best result."), ("Review", "We compare photos at the end of the course and plan maintenance.")],
    facts=[("Sessions", "6 to 8"), ("Time", "30 to 60 min"), ("Downtime", "None"), ("Feels like", "A warm massage")],
    faqs=[("When do results show?", "Skin often looks smoother after the first few sessions, with the full effect developing over the 3 months that follow a course."), ("Is it safe?", "Venus Legacy is a non-invasive, clinically established technology. We check your medical history at consultation."), ("Can I exercise afterwards?", "Yes. Drink plenty of water and carry on as normal.")],
    compare="jaw")

treatment(slug="waxing", group="body", title="Lycon Waxing", em="Lycon", img="ph-waxing.jpg",
    short="Premium Lycon hot wax, including Lycon Advanced for short, stubborn hair.",
    intro="Premium Lycon wax, the professional's choice for sensitive skin. It grips the hair, not the skin, so waxing is gentler, quicker and cleaner, and it lifts hair as short as 1 mm.",
    brand=dict(name="LYCON", line="Precision Waxing", note="Premium professional wax, made in Australia since 1978. Balance is a Lycon waxing salon.", logo="lycon-logo"),
    body=["Lycon is one of the best-known names in professional waxing. Its low-temperature hot waxes shrink-wrap each hair and lift it from the root without sticking to the skin, so there is less pulling, less redness and a smoother finish than with ordinary strip wax.",
          "<strong>Lycon waxing.</strong> Our everyday service, with Lycon hot wax for the face, underarms and bikini line, and Lycon strip wax for larger areas like legs, arms and back.",
          "<strong>Lycon Advanced waxing.</strong> Uses LYCOJET, Lycon's advanced stripless hot wax. It goes on in a thin layer, about a third of the thickness of regular hot wax, and at a low temperature, and it removes hair as short as 1 mm. It is ideal for short, coarse or stubborn hair and for the most delicate areas: brows, lip, underarms, Brazilian and Hollywood. It is gentle enough to be re-applied several times on just-waxed skin to catch every last hair."],
    benefits=["Lycon waxing for face and body", "Lycon Advanced (LYCOJET) for short, stubborn hair", "Brazilian, Hollywood, bikini and underarm", "Brow, lip and chin", "Half and full leg, arms, back and chest", "Men's waxing"],
    steps=[("Grow it", "Lycon grips hair from 1 mm, but for your first wax let it grow for about two weeks after shaving."), ("Wax", "Skin is cleansed and prepared, then waxed with Lycon. Most appointments take 10 to 45 minutes."), ("Aftercare", "For 12 to 24 hours avoid hot showers and baths, pools, saunas, sunbeds, tanning and tight clothing.")],
    facts=[("Wax", "Lycon"), ("Hair length", "From 1 mm"), ("Time", "10 to 45 min"), ("Regrowth", "3 to 5 weeks")],
    faqs=[("What is Lycon?", "Lycon is a premium professional wax brand from Australia. Its hot waxes work at a low temperature and grip the hair rather than the skin, which makes them kinder to sensitive areas."),
          ("Lycon or Lycon Advanced?", "Lycon waxing suits most areas and most hair. Lycon Advanced uses LYCOJET stripless wax for very short, coarse or stubborn hair and the most delicate areas. Not sure? Ask at your appointment and your therapist will choose."),
          ("Does Lycon hurt less?", "Most clients find it noticeably more comfortable. Because the wax does not stick to the skin, there is less pulling and less redness afterwards."),
          ("Can I wax if I use retinol?", "Stop retinol products on the area for a week before a facial wax, and tell your therapist about any skin medication."),
          ("Does it get easier?", "Yes. Regular waxing weakens the follicle, so hair returns finer and less dense.")])

treatment(slug="massage", group="body", title="Massage", em="Massage", img="ph-massage.jpg",
    short="Swedish, deep tissue, Indian head, hot stone and pregnancy massage.",
    intro="A quiet room, warm towels and a therapist who reads what your body needs. Choose a style or tell us how you feel and we will tailor it.",
    body=["Swedish massage for relaxation and circulation. Deep tissue for stubborn knots and tension. Hot stone for warmth that reaches deep into the muscle. Indian head for the scalp, neck and shoulders. Pregnancy massage adapted for comfort in every trimester after the first."],
    benefits=["Swedish, deep tissue, hot stone", "Indian head massage", "Pregnancy massage", "Back, neck and shoulder or full body"],
    steps=[("Tell us", "A short chat about tension, injuries and pressure."), ("Treatment", "30, 60 or 90 minutes."), ("Rest", "Water, a few minutes of quiet and you are back to the day.")],
    facts=[("Time", "30 to 90 min"), ("Pressure", "Your choice"), ("Downtime", "None"), ("Add on", "Hot stones")],
    faqs=[("Which massage should I book?", "If you are unsure, book a full body and tell your therapist what you want from it. They will blend styles."), ("Can I have a massage while pregnant?", "Yes, from the second trimester, with a therapist trained in pregnancy massage.")])

treatment(slug="what-is-cellulite", group="skin-concerns", title="What Is Cellulite?", em="Cellulite", img="ph-cellulite.jpg",
    short="What causes dimpled skin and which treatments actually help.",
    intro="Cellulite is the dimpled, uneven texture that appears when fat cells push against the connective bands under the skin. It affects most women, at every size, and it responds to the right treatment.",
    body=["The bands that anchor skin to muscle run vertically in women, so when fat cells enlarge or skin loses firmness the surface puckers between them. Hormones, genetics, circulation and skin thickness all play a part.",
          "Creams cannot reach the structure that causes it. Radio-frequency treatment such as Venus Legacy warms the deeper tissue, stimulates collagen and improves circulation, which smooths the surface over a course."],
    benefits=["Most visible on thighs, glutes and abdomen", "Not caused by weight alone", "Improves with collagen stimulation and circulation", "Best treated as a course, then maintained"],
    steps=[("Consultation", "We grade the cellulite and photograph the area."), ("Venus Legacy course", "6 to 8 weekly sessions of radio-frequency."), ("Maintenance", "A session every 1 to 3 months holds the result.")],
    facts=[("Treated with", "Venus Legacy"), ("Sessions", "6 to 8"), ("Downtime", "None"), ("Results", "Build over 3 months")],
    faqs=[("Will exercise remove it?", "Exercise helps tone the muscle underneath and improves circulation, but it rarely removes cellulite on its own."), ("Does the result last?", "With maintenance sessions and a steady weight, yes.")])

treatment(slug="anti-ageing-hydration", group="skin-concerns", title="Anti-Ageing & Hydration", em="Hydration", img="ph-hydration.jpg",
    short="Fine lines, dullness and dehydration, treated from the inside out.",
    intro="From our mid twenties we lose about one percent of collagen each year. Hydration drops, texture roughens and fine lines settle in. We rebuild from below with treatments chosen for your skin.",
    body=["Microneedling and peels prompt the skin to make new collagen. Elemis Biotec and CACI lift and firm with electrical currents and LED. Alumier MD and Dermalogica facials restore the barrier and lock in moisture.",
          "Your consultation decides the mix. Most clients start with a course and move to a monthly facial."],
    benefits=["Fine lines and loss of firmness", "Dull, dehydrated or uneven skin", "Pigmentation and sun damage", "Tailored home care to hold the result"],
    steps=[("Skin analysis", "We look at texture, hydration, pigmentation and lines."), ("Course", "Typically 3 to 6 treatments, 2 to 4 weeks apart."), ("Maintain", "A facial every 4 to 6 weeks and the right products at home.")],
    facts=[("Approach", "Course then maintain"), ("Options", "Peels, needling, CACI"), ("Downtime", "0 to 2 days"), ("Home care", "Alumier MD, Dermalogica")],
    faqs=[("Where do I start?", "Book a skin consultation. We will recommend one treatment to begin with and build from there."), ("Can treatments be combined?", "Yes. Many of our best results come from pairing a collagen treatment with a hydrating facial.")],
    compare="texture")

treatment(slug="nails-manicure", group="beauty", title="Nails & Manicure", em="Nails", img=None,
    short="Classic, gel and luxury manicures with immaculate finish.",
    intro="A tidy, well-shaped set of nails is the fastest finish there is. Classic polish, long-wear gel or a luxury manicure with hand massage and mask.",
    body=["We shape, tidy cuticles, buff and finish with your choice of polish. Gel manicures cure under LED for a chip-free fortnight or more."],
    benefits=["Classic file and polish", "Gel manicure, 2 to 3 weeks of wear", "Luxury manicure with scrub, mask and massage", "Gel removal and nail repair"],
    steps=[("Shape", "File, cuticle work and buff."), ("Colour", "Polish or gel, cured under LED."), ("Finish", "Oil and hand cream.")],
    facts=[("Time", "30 to 60 min"), ("Gel wear", "2 to 3 weeks"), ("Downtime", "None"), ("Removal", "Book with your next set")],
    faqs=[("How long does gel last?", "Two to three weeks with normal wear."), ("Do you remove gel from another salon?", "Yes. Add removal when booking.")])

treatment(slug="lashes", group="beauty", title="Lashes", em="Lashes", img=None,
    short="Lash lifts and extensions for a wide-awake look.",
    intro="A lash lift curls your own lashes from the root for 6 to 8 weeks. Extensions add length and volume lash by lash. Both wake up the eyes without daily mascara.",
    body=["Lash lifts are tinted for extra definition. Extensions come in classic, hybrid and volume sets, applied individually and refilled every 2 to 3 weeks."],
    benefits=["Lash lift and tint", "Classic, hybrid and volume extensions", "Infills every 2 to 3 weeks", "Patch test 48 hours before a first appointment"],
    steps=[("Patch test", "48 hours before your first lash treatment."), ("Treatment", "45 minutes for a lift, up to 2 hours for a full set."), ("Care", "Keep lashes dry for 24 hours and brush daily.")],
    facts=[("Lift lasts", "6 to 8 weeks"), ("Full set", "Up to 2 hrs"), ("Infills", "2 to 3 weeks"), ("Patch test", "Required")],
    faqs=[("Lift or extensions?", "A lift suits naturally long lashes and minimal upkeep. Extensions give length and volume you cannot get from your own lashes."), ("Can I wear mascara?", "With a lift, yes after 24 hours. With extensions, avoid it.")])

treatment(slug="pedicure", group="beauty", title="Pedicure", em="Pedicure", img=None,
    short="Restorative pedicures with hard-skin removal and gel polish.",
    intro="Feet carry you everywhere and rarely get thanks. A pedicure here removes hard skin, tidies nails and cuticles and finishes with polish or long-wear gel.",
    body=["Choose a classic pedicure or a luxury version with a warm soak, scrub, mask and lower-leg massage."],
    benefits=["Hard-skin removal", "Nail and cuticle care", "Classic or gel polish", "Luxury pedicure with massage"],
    steps=[("Soak", "Warm soak and hard-skin removal."), ("Shape", "Nails, cuticles and buff."), ("Finish", "Polish or gel and a foot massage.")],
    facts=[("Time", "45 to 75 min"), ("Gel wear", "3 to 4 weeks"), ("Downtime", "None"), ("Best in", "Open shoes")],
    faqs=[("How often should I book?", "Every 4 to 6 weeks keeps feet in good condition."), ("Can you treat very hard skin?", "Yes. Our therapists use professional files and softeners.")])

treatment(slug="expert-brows-lashes", group="beauty", title="Expert Brows & Lashes", em="Brows", img=None,
    short="Million Dollar Brows and precision lash work by expert therapists.",
    intro="Brows frame the face. Our expert brow and lash service combines mapping, shaping, tinting and Million Dollar Brows techniques to create a shape that suits you and lasts.",
    body=["We map your brows to your bone structure first, then shape with wax and tweezers, tint to the right depth and finish with lamination or a lash treatment if you want it."],
    benefits=["Brow mapping and shaping", "Tinting and lamination", "Million Dollar Brows", "Lash lift and tint add-on"],
    steps=[("Map", "We measure and mark the ideal shape."), ("Shape", "Wax, tweeze and tint."), ("Set", "Lamination or brow gel to finish.")],
    facts=[("Time", "30 to 60 min"), ("Tint lasts", "4 to 6 weeks"), ("Lamination", "6 to 8 weeks"), ("Patch test", "Required for tint")],
    faqs=[("What is brow lamination?", "A treatment that sets brow hairs in place so they look fuller and more uniform for up to 8 weeks."), ("Will you change my shape?", "Only with you. Mapping shows the options before anything is removed.")])

treatment(slug="alumier-md-peels", group="skin", title="Alumier MD Peels", em="Peels", img="ph-peel.jpg",
    short="Medical-grade chemical peels for pigmentation, acne and texture.",
    intro="Alumier MD peels are medical-grade resurfacing treatments that lift away dull, damaged surface cells and prompt the skin to renew. Pigmentation fades, breakouts calm and texture smooths.",
    body=["Each peel is chosen for your concern: Glow Peel for radiance and tone, Lactic for dehydrated skin, Salicylic for oily and breakout-prone skin. Peels are only available from clinics with trained Alumier MD professionals.",
          "Most clients book a course of three, two to four weeks apart, with Alumier home care between visits."],
    benefits=["Pigmentation, sun damage and uneven tone", "Acne, congestion and post-breakout marks", "Rough texture and fine lines", "Light flaking for a few days, then noticeably brighter skin"],
    steps=[("Prep", "Two weeks on Alumier home care so the peel works evenly."), ("Peel", "30 to 45 minutes in clinic. Expect tingling, not pain."), ("Renew", "Light flaking on days 2 to 4. Skin looks clearer by day 7.")],
    facts=[("Course", "3 peels"), ("Time", "30 to 45 min"), ("Downtime", "2 to 4 days light flaking"), ("Home care", "Alumier MD")],
    faqs=[("Will my skin peel visibly?", "Usually light flaking, like after a day in the sun. Not everyone flakes at all."), ("Can I have a peel in summer?", "Yes, with daily SPF. We use a lower strength if you are in the sun a lot.")],
    video=("reset.mp4", "reset-poster.jpg", "Your skin deserves a reset"))

treatment(slug="dermalogica-treatments", group="skin", title="Dermalogica Treatments", em="Dermalogica", img="ph-facial.jpg",
    short="Pro skin facials mapped to your skin, with professional-only actives.",
    intro="Dermalogica professional facials start with Face Mapping, a zone-by-zone analysis of your skin, then use professional-strength products to treat what it finds.",
    body=["ProSkin 30 is a targeted treatment for one concern. ProSkin 60 is the full experience: double cleanse, exfoliation, extraction if needed, massage, mask and professional actives. Both can include Pro Power Peel or Pro Bright add-ons."],
    benefits=["Face Mapping skin analysis", "ProSkin 30 and ProSkin 60", "Pro Power Peel and Pro Bright add-ons", "Home-care plan with Dermalogica products"],
    steps=[("Face Mapping", "We analyse 14 zones of the face."), ("Treatment", "30 or 60 minutes, customised on the day."), ("Plan", "A simple routine for home.")],
    facts=[("Time", "30 or 60 min"), ("Downtime", "None"), ("Frequency", "Every 4 to 6 weeks"), ("Products", "Dermalogica")],
    faqs=[("Which facial should I book?", "ProSkin 60 for a first visit. It gives time for a full analysis and treatment."), ("Is it suitable for sensitive skin?", "Yes. The treatment adapts to what Face Mapping shows.")])

treatment(slug="lumenis-stellar-m22-ipl", group="skin", title="Lumenis Stellar M22 IPL", em="IPL", img="rosacea-after.jpg",
    hero_video=("stellar-m22.mp4", "stellar-m22-poster.jpg", "Lumenis Stellar M22: from the company that invented IPL"),
    short="Intense pulsed light for redness, rosacea, pigmentation and thread veins.",
    intro="The Lumenis Stellar M22 is a medical-grade IPL platform. Filtered light is absorbed by redness, pigment and broken capillaries, which fade over the weeks after treatment while the surrounding skin is unharmed.",
    body=["It is our treatment of choice for rosacea and facial redness, sun spots and pigmentation, thread veins on the face and legs, and overall photo-rejuvenation.",
          "Many clients see a clear change after the first session. We recommend a course of five sessions for the most even, lasting result."],
    benefits=["Rosacea and facial redness", "Sun damage and age spots", "Thread veins and broken capillaries", "Skin rejuvenation and tone"],
    steps=[("Consultation and patch test", "We confirm suitability and test the settings."), ("Treatment", "20 to 40 minutes. Expect a warm snap with each pulse."), ("Fade", "Redness settles in hours, pigment darkens then flakes off within 1 to 2 weeks.")],
    facts=[("Sessions", "5 recommended"), ("Time", "20 to 40 min"), ("Downtime", "Minimal"), ("Patch test", "Required")],
    faqs=[("Does IPL hurt?", "Each pulse feels like a warm flick. Cooling gel and the M22 sapphire tip keep it comfortable."), ("Can I have IPL with a tan?", "No. Skin must be free of tan, real or fake, for four weeks before treatment.")],
    compare="rosacea")

treatment(slug="caci-non-surgical-facelift", group="skin", title="CACI Non-Surgical Facelift", em="CACI", img="ph-caci.jpg",
    short="Microcurrent facial that lifts and tones the face, jaw and eyes, with no needles and no downtime.",
    intro="A non-surgical facelift that works the way exercise works on the body. Gentle microcurrent lifts and tones the facial muscles, softening lines and redefining the jaw, cheeks and eyes, with no needles and no downtime.",
    body=["CACI uses tiny, painless electrical impulses to re-educate the muscles of the face. Muscles that have dropped with age are lifted and firmed, and the skin above looks tighter, smoother and brighter. It is a non-invasive, cost-effective alternative to fillers.",
          "Results build over a course of treatments, then a regular maintenance session keeps the face lifted. Your therapist plans the course with you at consultation.",
          "<strong>Our CACI treatments.</strong> CACI Ultimate Anti-Ageing, our most complete lifting facial. CACI Healing Booster, to calm, hydrate and restore the skin. CACI Eye, for puffiness, dark circles and fine lines around the eyes. CACI Neck and Jowl Lift, to firm the jawline and neck."],
    benefits=["Lifts and tones sagging facial muscles", "Softens fine lines and wrinkles", "Firms the jawline, jowls and neck", "Brightens and plumps tired skin", "Reduces puffiness around the eyes", "No needles, no downtime"],
    steps=[("Consultation", "We look at your skin and the areas you want to lift, and choose the right CACI treatment."), ("Treatment", "Gentle microcurrent is worked over the face. Most clients find it relaxing, and many say it feels like a light tingle."), ("Results", "Skin looks lifted and fresher straight away, and the effect builds with every session in the course.")],
    facts=[("Sessions", "Course recommended"), ("Downtime", "None"), ("Needles", "None"), ("Feels like", "A light tingle")],
    faqs=[("How does CACI work?", "Microcurrent gently stimulates the facial muscles, much like exercise tones the body. Toned muscles sit higher, so the face looks lifted and firmer."),
          ("Is CACI an alternative to fillers?", "For many clients, yes. CACI lifts and firms without needles, and suits anyone who wants a natural, gradual result."),
          ("How many sessions will I need?", "A course gives the best result, followed by regular maintenance. We plan the number of sessions with you at consultation."),
          ("Is there any downtime?", "None. You can go straight back to work or out for the evening.")])

treatment(slug="microneedling", group="skin", title="Microneedling", em="Microneedling", img="ph-microneedling.jpg",
    short="Collagen induction for scarring, texture, pores and fine lines.",
    intro="Microneedling creates thousands of micro-channels in the skin, which triggers the repair process and new collagen. It is one of the most effective treatments we offer for acne scarring, texture and pores.",
    body=["We use a medical-grade pen with sterile, single-use cartridges. Numbing cream makes it comfortable, and the skin is treated with serums chosen for your concern as the channels are open.",
          "Skin looks pink for a day or two and glows within a week. Collagen keeps building for three months after each session."],
    benefits=["Acne scarring and enlarged pores", "Fine lines and loss of firmness", "Uneven texture and tone", "Stretch marks on the body"],
    steps=[("Numb", "Topical anaesthetic for 20 to 30 minutes."), ("Needle", "The pen passes over each area at the depth it needs."), ("Recover", "Pink for 24 to 48 hours, then glowing.")],
    facts=[("Sessions", "3 to 6"), ("Time", "60 min"), ("Downtime", "1 to 2 days"), ("Results", "Build over 3 months")],
    faqs=[("Does microneedling hurt?", "With numbing cream most clients describe it as a vibration. Some areas, like the forehead, feel more than others."), ("How soon can I wear make-up?", "After 24 hours. Use mineral make-up for the first few days.")],
    video=("microneedling.mp4", "microneedling-poster.jpg", "Why microneedling works"))

treatment(slug="microneedling-with-exosomes", group="skin", title="Microneedling with Exosomes", em="Exosomes", img="undereye-after.jpg",
    short="Needling boosted with exosomes for faster repair and deeper renewal.",
    intro="Exosomes are the messengers cells use to tell each other to repair. Applied while microneedling channels are open, they amplify the renewal signal, calm inflammation and speed recovery.",
    body=["The result is a stronger version of microneedling: less redness afterwards, faster healing and a more noticeable change in texture, tone and firmness after each session."],
    benefits=["Faster recovery than standard needling", "Stronger improvement in texture and firmness", "Calms redness and inflammation", "Ideal for scarring, ageing and dull skin"],
    steps=[("Numb", "Topical anaesthetic."), ("Needle and infuse", "Exosome serum applied during and after needling."), ("Recover", "Mild pinkness for about a day.")],
    facts=[("Sessions", "3"), ("Time", "60 to 75 min"), ("Downtime", "About 1 day"), ("Boost", "Exosome serum")],
    faqs=[("What are exosomes made from?", "Lab-cultured, cell-derived vesicles that are purified and sterile. They contain no live cells."), ("Is it worth the upgrade?", "If you want faster recovery and a stronger result per session, yes.")],
    compare="undereye")

treatment(slug="idenel-liquid-microneedling", group="skin", title="Idenel Liquid Microneedling", em="Idenel", img="eyes-after.jpg", new=True,
    short="Needle-free renewal: the results of microneedling with no needles at all.",
    intro="Idenel is a new liquid microneedling treatment. A patented formula creates micro-channels in the skin the way needles would, delivering actives deep into the skin with no device, no bleeding and no numbing.",
    body=["It suits clients who want the lift and glow of needling without the needles, and delicate areas such as the eyes, neck and hands.",
          "Skin feels warm and looks flushed for a few hours, then clearer and tighter over the following days."],
    benefits=["No needles, no numbing cream", "Delicate areas: eyes, neck, hands", "Brightens, tightens and smooths", "Can be combined with facials and peels"],
    steps=[("Cleanse", "Skin is prepared and the formula applied."), ("Activate", "A warm, tingling sensation for 10 to 15 minutes."), ("Glow", "Flushed for a few hours, brighter by the next day.")],
    facts=[("Sessions", "3 to 4"), ("Time", "45 min"), ("Downtime", "A few hours"), ("Needles", "None")],
    faqs=[("Is it as effective as needling?", "For brightening, tightening and hydration it is close. Deep scarring still responds best to the pen."), ("Can I have it before an event?", "Yes, two to three days before.")],
    compare="eyes")

for _t in T:
    _t["name"] = _t["title"]                      # plain text
    _t["title"] = html.escape(_t["title"], quote=False)
    _t["short"] = html.escape(_t["short"], quote=False)
TMAP = {t["slug"]: t for t in T}

# ---------------------------------------------------------------- results, reels, posts
RESULTS = [
    ("jaw", "Jawline & neck tightening", "Venus Legacy skin tightening, profile view"),
    ("undereye", "Under-eye darkness", "Polynucleotide treatment under the eye"),
    ("rosacea", "Redness · after 1 treatment", "Lumenis M22 IPL for rosacea"),
    ("eyes", "Eye area rejuvenation", "Brighter, firmer under-eyes"),
    ("texture", "Texture & pigmentation", "Peels and microneedling for texture"),
    ("lips", "Lip hydration", "Hydrated, defined lips"),
]
RATIO = {"jaw": "603/1395", "rosacea": "603/935", "undereye": "1000/629", "eyes": "1000/631", "texture": "1000/633", "lips": "1000/627"}
REELS = [
    ("microneedling.mp4", "microneedling-poster.jpg", "Why microneedling works", "It is all about collagen. Tiny channels tell the skin to rebuild itself."),
    ("lumadoc.mp4", "lumadoc-poster.jpg", "Polynucleotides for tired eyes", "Dark circles and crepey skin under the eye, treated with LumaDoc."),
    ("reset.mp4", "reset-poster.jpg", "Your skin deserves a reset", "Dull skin, uneven texture, stubborn pigmentation and post-breakout marks."),
    ("stellar-m22.mp4", "stellar-m22-poster.jpg", "Who invented IPL?", "Lumenis did, over 30 years ago. Their Stellar M22 treats more than 30 skin concerns, here in Navan."),
]
POSTS = [
    dict(slug="why-microneedling-works", title="Why microneedling works", date="Skin · 4 min read", img="microneedling-poster.jpg", video=("microneedling.mp4", "microneedling-poster.jpg"),
         summary="It is all about collagen. Here is what happens under the skin after a treatment.",
         body=["<p>Collagen is the scaffolding that keeps skin firm, smooth and plump. From our mid twenties we lose about one percent of it a year, and sun, stress and breakouts speed that up. Fine lines settle in, pores look larger and old scars stop fading.</p>",
               "<h2>Stimulating it again</h2><p>Microneedling creates thousands of microscopic channels in the skin. Each one is a tiny, controlled injury, and the body answers injury with repair. Growth factors flood the area, fibroblasts switch on and new collagen and elastin are laid down over the following weeks.</p>",
               "<p>Because the channels are so small, the surface heals within a day or two. The remodelling underneath carries on for about three months, which is why results keep improving long after you leave the clinic.</p>",
               "<h2>What it is best for</h2><p>Acne scarring, enlarged pores, uneven texture and early lines respond best. A course of three to six sessions, four to six weeks apart, gives the strongest result. Adding exosomes speeds recovery and deepens the response.</p>",
               '<p><a class="link" href="../treatments/microneedling.html">Read about microneedling at Balance ' + ARROW + '</a></p>']),
    dict(slug="your-skin-deserves-a-reset", title="Your skin deserves a reset", date="Skin · 3 min read", img="reset-poster.jpg", video=("reset.mp4", "reset-poster.jpg"),
         summary="Dull skin, uneven texture, stubborn pigmentation, post-breakout marks. A peel is where we start.",
         body=["<p>Skin that looks tired usually has one thing in common: a build-up of dead cells on the surface. Light scatters off it instead of bouncing back, pigment sits in it, and products cannot get through it.</p>",
               "<h2>Resurfacing, properly</h2><p>An Alumier MD peel dissolves that layer in a controlled way and signals the skin to renew. Pigmentation lifts, post-breakout marks fade and texture smooths. Downtime is a few days of light flaking, not a week indoors.</p>",
               "<p>We prepare your skin with two weeks of home care first so the peel works evenly, then book a course of three, spaced two to four weeks apart.</p>",
               '<p><a class="link" href="../treatments/alumier-md-peels.html">See Alumier MD peels ' + ARROW + '</a></p>']),
    dict(slug="polynucleotides-for-tired-eyes", title="Polynucleotides for tired eyes", date="Skin · 5 min read", img="undereye-after.jpg", video=("lumadoc.mp4", "lumadoc-poster.jpg"),
         summary="Dark circles and crepey skin under the eye are hard to treat. Polynucleotides change that.",
         body=["<p>The skin under the eye is the thinnest on the body. It loses collagen early, shows every shadow and reacts badly to aggressive treatment. For years the options were concealer or filler.</p>",
               "<h2>Repair, not volume</h2><p>Polynucleotides are purified DNA fragments that signal the skin to repair itself. Injected in a series of tiny deposits, they improve hydration, thickness and elasticity, so darkness lifts and the crepey texture smooths. The LumaDoc protocol we use is designed for this delicate area.</p>",
               "<p>Most clients have two to three sessions, three weeks apart, and see the change build over two months.</p>",
               '<p><a class="link" ' + BOOK + '>Book an online consultation ' + ARROW + '</a></p>'], compare="undereye"),
    dict(slug="what-cellulite-really-is", title="What cellulite really is", date="Body · 3 min read", img="ph-cellulite.jpg",
         summary="It is not about weight. It is about the bands under the skin, and radio frequency reaches them.",
         body=["<p>Cellulite affects around nine in ten women at every size. It appears when fat cells push up against the fibrous bands that anchor skin to muscle, puckering the surface between them.</p>",
               "<h2>Why creams fail</h2><p>The structure that causes cellulite sits well below where a cream can reach. Treatment has to warm the deeper tissue, stimulate collagen and improve circulation.</p>",
               "<h2>What works</h2><p>Venus Legacy does exactly that with multi-polar radio frequency and pulsed electromagnetic fields. A course of six to eight sessions smooths the surface and tightens the skin, with no downtime.</p>",
               '<p><a class="link" href="../treatments/what-is-cellulite.html">More on cellulite ' + ARROW + '</a></p>']),
]

PRICES = [   # (section id, section title, [(group, note, [(treatment, detail, price in euro)])])
    ("skin", "Skin & face", [
        ("CACI", "", [("CACI Eye", "", 65), ("CACI Healing Booster", "", 119), ("CACI Ultimate Anti-Ageing", "", 135), ("CACI Neck + Jowl Lift", "", 69)]),
        ("Microneedling", "", [("BioPen Microneedling", "", 130), ("Microneedling", "", 160), ("Idenel Liquid Needling", "", 239)]),
        ("Lumenis M22 IPL", "", [("Face", "", 255), ("Hands", "", 120), ("Neck", "", 175), ("Neck & décolletage", "", 299), ("Pigmentation", "", 255), ("Thread vein removal", "", 255),
                                 ("Leg vein removal", "30 min", 195), ("Leg vein removal", "40 min", 195), ("Leg vein removal", "60 min", 200)]),
        ("Alumier MD peels & facials", "", [("Advanced Peel", "", 135), ("Deep Moisturising Treatment", "", 115), ("Enzyme Treatment", "", 115), ("Express Luxury Facial", "", 50),
                                            ("Luxury Facial", "", 175), ("Refining Clay Treatment", "", 115), ("Crystal Clear Complexion", "", 85), ("Décolletage Peel", "", 115),
                                            ("Detox Clear", "", 115), ("Glow Peel", "", 115), ("Radiant 20/10", "", 115), ("Radiant 30", "", 115), ("Vitamin A Boost", "", 20)]),
        ("Dermalogica facials", "", [("Age Smart Treatment", "", 70), ("Active Clearing Treatment", "", 65), ("Balance Custom Facial Treatment", "", 80), ("Prescriptive Facial", "", 65),
                                     ("MicroZone Facial", "Mini facial", 40), ("Pro Power Peel 30", "", 75), ("Pro Power Peel 60", "", 95), ("The Balance Express Facial Treatment", "", 40),
                                     ("UltraCalming Treatment", "", 65)]),
    ]),
    ("body", "Body contouring", [
        ("Venus Legacy", "Pay per session, or save with a course.", [
            ("Face", "Course of 6 + 2 free: €690", 115), ("Neck + jowls", "Course of 6 + 2 free: €534", 89), ("Thigh", "Course of 10: €550", 110), ("Thighs", "Course of 10: €1,100", 220),
            ("Back fat", "Course of 10: €550", 110), ("Hands", "Course of 10: €445", 89), ("Knees + lower legs", "Course of 10: €550", 110), ("Arms", "Course of 10: €445", 89),
            ("Brazilian bum lift", "Course of 10: €465", 93), ("Stomach front / flanks", "Course of 10: €665", 133), ("Stomach back / love handles", "Course of 10: €665", 133)]),
    ]),
    ("injectables", "Injectables", [
        ("Anti-wrinkle injections", "", [("1 ml", "", 350), ("1 area", "", 120), ("2 areas", "", 260), ("3 areas", "", 300), ("4 areas", "", 325), ("5 areas", "", 350)]),
        ("Botox", "", [("1 area", "", 200), ("2 areas", "", 260), ("3 areas", "", 300), ("5 areas", "", 300)]),
        ("Fillers & skin boosters", "", [("Lip filler", "", 350), ("Profhilo", "Single session", 350), ("Profhilo", "2 sessions", 650)]),
        ("Medical treatments", "", [("Hyperhidrosis", "Excessive sweating", 600), ("Jaw clenching", "", 450)]),
    ]),
    ("beauty", "Beauty", [
        ("Lashes", "", [("Lash lift", "", 45), ("Lash tint", "", 15)]),
        ("Eyebrows", "", [("Eye combo", "", 35), ("Eyebrow tint", "", 10), ("Eyebrow wax / trim", "", 15)]),
        ("Manicure", "", [("French manicure", "", 30), ("Luxury manicure + polish", "", 45), ("Mini manicure", "", 30), ("Mini manicure with French polish", "", 25)]),
        ("Pedicure", "", [("Margaret Dabbs pedicure", "30 min", 30), ("Margaret Dabbs pedicure", "45 min", 45), ("Shellac feet", "", 28), ("Margaret Dabbs manicure + pedicure", "", 79)]),
    ]),
    ("waxing", "Waxing", [
        ("Bikini", "", [("Bikini wax", "10 min", 20), ("Brazilian", "25 min", 51), ("California (extended)", "15 min", 29), ("Hollywood", "40 min", 61)]),
        ("Body", "", [("Full arm", "30 min", 33), ("Forearm", "15 min", 21), ("Underarm", "10 min", 20), ("Full leg", "30 min", 33), ("Half leg", "15 min", 28), ("3/4 leg", "20 min", 26)]),
        ("Face", "", [("Eyebrow", "10 min", 15), ("Nose", "10 min", 13), ("Lip", "10 min", 13), ("Chin", "10 min", 13)]),
        ("Male", "", [("Male waxing", "40 min", 70), ("Full chest", "30 min", 50), ("Full back incl. neck", "30 min", 40), ("Upper back + shoulders", "30 min", 25)]),
        ("Combos", "", [("Brazilian + full legs, underarms free", "45 min", 71), ("Lip + chin", "10 min", 21)]),
    ]),
]

# ---------------------------------------------------------------- shared html
PRE = """<script>(function(){try{var d=document.documentElement;d.className=d.className.replace('no-js','');if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;d.classList.add('anim');if(sessionStorage.getItem('bc-pt')==='1')d.classList.add('pt-in');if(sessionStorage.getItem('bc-intro'))d.classList.add('intro-seen');setTimeout(function(){d.classList.remove('anim','pt-in')},3000)}catch(e){}})()</script>"""
# Opening hours, Monday first. None = closed. Times are 24h "HH:MM".
HOURS = (("Monday", None), ("Tuesday", ("10:00", "18:00")), ("Wednesday", ("10:00", "18:00")), ("Thursday", ("10:00", "21:00")),
         ("Friday", ("10:00", "20:00")), ("Saturday", ("09:00", "18:00")), ("Sunday", ("12:00", "19:00")))
def _t(x):
    h, m = int(x[:2]), x[3:]
    return f"{h % 12 or 12}{'' if m == '00' else ':' + m}{'am' if h < 12 else 'pm'}"
def hours_list(cls="hrs"):
    """The week's opening hours. site.js marks today's row."""
    rows = "".join(f'<li data-dow="{(i + 1) % 7}"><b>{d}</b><em>{_t(h[0]) + " – " + _t(h[1]) if h else "Closed"}</em></li>' for i, (d, h) in enumerate(HOURS))
    return f'<ul class="{cls}">{rows}</ul>'
HOURS_SHORT = "Open late until 9pm Thursdays and 8pm Fridays"

def ld_clinic():
    """The clinic's details in the format Google reads for local results."""
    import json
    d = {"@context": "https://schema.org", "@type": ["BeautySalon", "MedicalBusiness"], "@id": SITE + "/#clinic",
         "name": "Balance Clinic Spa Beauty", "alternateName": "Balance Clinic Navan", "url": SITE + "/",
         "description": "Medical aesthetic clinic, spa and beauty salon in Navan, Co. Meath: laser hair removal, skin treatments, body contouring, massage, waxing and beauty.",
         "image": SITE + "/assets/img/hero-poster.jpg", "logo": SITE + "/assets/img/favicon.svg",
         "telephone": "+353 46 906 0333", "email": EMAIL, "priceRange": "€€", "currenciesAccepted": "EUR",
         "address": {"@type": "PostalAddress", "streetAddress": "8 Trimgate Street, Townparks", "addressLocality": "Navan", "addressRegion": "Co. Meath", "postalCode": "C15 DHE9", "addressCountry": "IE"},
         "areaServed": [{"@type": "City", "name": "Navan"}, {"@type": "AdministrativeArea", "name": "County Meath"}],
         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": h[0], "closes": h[1]} for d, h in HOURS if h],
         "hasMap": MAPS, "sameAs": [u for _, u, _ in SOCIAL]}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + '</script>'

LD_CLINIC = ld_clinic()

def head(title, desc, rel, extra=""):
    return f'''<!doctype html>
<html lang="en-IE" class="no-js{" promo-on" if (BLACK_FRIDAY or OFFER_SEASON == "christmas") else ""}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#1C3A2A">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}/assets/img/hero-poster.jpg">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Balance Clinic Spa Beauty">
<meta property="og:locale" content="en_IE">
<meta name="twitter:card" content="summary_large_image">
%%SEO%%
{LD_CLINIC}
<link rel="icon" href="{rel}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Jost:wght@300;400;500&display=swap">
<link rel="stylesheet" href="{rel}assets/css/site.css">
{PRE}
{extra}</head>
<body>
<canvas id="bgfx" aria-hidden="true"></canvas>
'''

PLUS_PATH = '<path d="M32 10v44M10 32h44"/>'
def intro():
    return f'''<div id="intro" aria-hidden="true">
  <div class="slats"><div class="slat"></div><div class="slat"></div><div class="slat"></div><div class="slat"></div><div class="slat"></div><div class="slat"></div></div>
  <div class="mark">
    <svg class="plus" viewBox="0 0 64 64">{PLUS_PATH}</svg>
    <div class="word"><img src="ASSETS/img/logo-white.png" alt=""></div>
  </div>
</div>
'''
def pt():
    return f'<div id="pt" aria-hidden="true"><svg class="plus" viewBox="0 0 64 64">{PLUS_PATH}</svg></div>\n'

def header(rel, current):
    nav = [("Treatments", "treatments/index.html", "treatments"), ("Laser", "laser/index.html", "laser"), ("Results", "results/index.html", "results"), ("About", "about/index.html", "about"), ("Price List", "price-list.html", "prices"), ("Vouchers", "shop/gift-vouchers.html", "vouchers"), ("Offers", "shop/offers.html", "offers") if OFFER_SEASON else ("Shop", "shop/index.html", "shop"), ("Blog", "blog/index.html", "blog"), ("Contact", "contact.html", "contact")]
    links = "".join(f'<a href="{rel}{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a>' for t, h, k in nav)
    groups = "".join(f'<div><h4>{g[1]}</h4>' + "".join(f'<a href="{rel}{turl(t)}">{t["title"]}</a>' for t in T if t["group"] == g[0]) + "</div>" for g in GROUPS)
    return bf_bar(rel) + f'''<header class="site-head" id="head">
  <a class="brand" href="{rel}index.html" aria-label="Balance Clinic Spa Beauty, home"><img src="{rel}assets/img/logo-white.png" alt="Balance Clinic · Spa · Beauty"></a>
  <nav class="site-nav" aria-label="Primary">{links}</nav>
  <div class="head-cta">
    <a class="btn btn-moss" {BOOK}>Book now</a>
    <button class="bag" type="button" data-basket-open aria-label="Open basket">{BAG_SVG}<b data-basket-count hidden>0</b></button>
    <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><i></i><i></i><i></i></button>
  </div>
</header>
<div class="menu" id="menu" data-lenis-prevent>
  <div class="inner">
    <nav class="primary" aria-label="Menu">
      <a href="{rel}index.html">Home</a>
      <a href="{rel}treatments/index.html">Treatments<i>{len(T)}</i></a>
      <a href="{rel}laser/index.html" class="has-sub" data-panel="mp-laser">Laser Hair Removal{CHEV}</a>
      <a href="{rel}price-list.html" class="has-sub" data-panel="mp-prices">Price List{CHEV}</a>
      <a href="{rel}results/index.html">Results</a>
      <a href="{rel}about/index.html">About</a>
      <a href="{rel}shop/gift-vouchers.html">Gift Vouchers{"<i>Black Friday</i>" if BLACK_FRIDAY else ""}</a>
{f'      <a href="{rel}shop/offers.html">{OFFER_SETS[OFFER_SEASON]["menu"]}<i>{OFFER_SETS[OFFER_SEASON]["menu_tag"]}</i></a>' + chr(10) if OFFER_SEASON else ""}      <a href="{rel}shop/index.html">Shop</a>
      <a {BOOK}>Book Now</a>
      <a href="{rel}contact.html">Contact</a>
      <a href="{rel}blog/index.html">Blog</a>
    </nav>
    <div class="groups">{groups}</div>
    <div class="foot"><span>{ADDRESS}</span>{social("social sm")}<span class="reach">{TEL}{MAIL}</span></div>
  </div>
  {laser_panels(rel)}
</div>
<div class="page">
'''

def footer(rel):
    body = "".join(f'<li><a href="{rel}{turl(t)}">{t["title"]}</a></li>' for t in T if t["group"] == "body")
    skin = "".join(f'<li><a href="{rel}{turl(t)}">{t["title"]}</a></li>' for t in T if t["group"] == "skin")
    return f'''</div>
<footer>
  <div class="inner">
    <div class="brand"><img src="{rel}assets/img/logo-white.png" alt="Balance Clinic · Spa · Beauty"><p>{ADDRESS}<br>{TEL}<br>{MAIL}</p>{hours_list("hrs foot-hrs")}{social()}</div>
    <div><h4>Body</h4><ul>{body}</ul></div>
    <div><h4>Skin</h4><ul>{skin}</ul></div>
    <div><h4>Clinic</h4><ul>
      <li><a href="{rel}results/index.html">Results</a></li><li><a href="{rel}about/index.html">About</a></li><li><a href="{rel}about/team.html">Meet the team</a></li><li><a href="{rel}price-list.html">Price list</a></li>
      <li><a href="{rel}shop/gift-vouchers.html">Gift vouchers</a></li><li><a {BOOK}>Book a treatment</a></li><li><a href="{rel}book/online-consultation.html">Online consultation</a></li>
      <li><a href="{rel}contact.html">Contact</a></li><li><a href="{rel}blog/index.html">Blog</a></li></ul></div>
  </div>
  <div class="bottom"><span>© <span id="yr">2026</span> Balance Clinic · Spa · Beauty</span><span class="legal"><a href="{rel}terms.html">Terms &amp; refunds</a><a href="{rel}privacy.html">Privacy</a><a href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">4.9 ★ on Google</a></span></div>
  <div class="giant" aria-hidden="true">Balance</div>
<div class="almlab-credit-row" style="display:flex;justify-content:center;padding:12px 16px 36px"><a class="almlab-credit" href="https://almlabmarketing.com" target="_blank" rel="noopener" aria-label="Website by AlmLab" style="display:inline-flex;align-items:center;gap:6px;color:rgba(255,255,255,.55);font-size:14px;letter-spacing:.04em;line-height:1;text-decoration:none;white-space:nowrap"><span>Website by</span><img src="https://almlabmarketing.com/almlab-credit.png" alt="AlmLab" width="138" height="52" loading="lazy" style="height:52px;width:auto;display:block"></a></div>
</footer>
{xmas_pop(rel)}<a class="fab" id="fab" {BOOK}><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>Book</a>
<div class="bk" id="basket" aria-hidden="true" data-lenis-prevent>
  <div class="scrim" data-basket-close></div>
  <aside class="panel" role="dialog" aria-modal="true" aria-labelledby="bk-title">
    <div class="bk-head"><h2 id="bk-title">Your basket</h2><span class="bk-n" data-basket-label></span><button class="bk-x" type="button" data-basket-close aria-label="Close basket"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
    <div class="bk-list" data-basket-list></div>
    <div class="bk-foot">
      <div class="bk-total"><span>Total</span><b data-basket-total>€0</b></div>
      <p class="bk-note">Prices are confirmed at your appointment.</p>
      <a class="btn btn-moss" href="{rel}basket.html" data-basket-go>Go to checkout {ARROW}</a>
      <button class="btn btn-ghost" type="button" data-basket-close>Keep browsing</button>
    </div>
  </aside>
</div>
<div class="bkt" id="bkt" role="status" aria-live="polite"><span></span><button type="button" data-basket-open>View basket</button></div>
<div id="lb" aria-hidden="true" role="dialog" aria-label="Media viewer" data-lenis-prevent>
  <div class="box"><video playsinline controls preload="none"></video><img alt="" hidden><button class="x" aria-label="Close video"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button><div class="t"></div></div>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.18/dist/lenis.min.js"></script>
<script src="{rel}assets/js/site.js"></script>
</body>
</html>
'''

def page(rel, title, desc, current, body, show_intro=False):
    out = head(title, desc, rel)
    if show_intro: out += intro().replace("ASSETS/", rel + "assets/")
    out += pt()
    return out + header(rel, current) + body + footer(rel)

def phero(rel, crumbs, title_html, lead, img=None, word=None, ctas="", video=None):
    side = ""
    if video:
        v, p, cap = video
        bg = f'<div class="bg"><video autoplay muted loop playsinline preload="metadata" poster="{rel}assets/img/{p}" src="{rel}assets/video/{v}" data-reel></video></div>'
        side = f'<div class="reel hero-reel" data-reveal><div class="phone" data-video="{rel}assets/video/{v}" data-poster="{rel}assets/img/{p}" data-title="{html.escape(cap)}" role="button" tabindex="0" aria-label="Play with sound: {html.escape(cap)}"><video muted loop playsinline preload="metadata" poster="{rel}assets/img/{p}" src="{rel}assets/video/{v}" data-reel></video><div class="ply"><span>{PLAY}</span><b>Watch with sound</b></div></div></div>'
        ctas += f'<button class="btn btn-ghost-light only-phone" type="button" data-video="{rel}assets/video/{v}" data-poster="{rel}assets/img/{p}" data-title="{html.escape(cap)}">Watch the video</button>'
    elif img:
        bg = f'<div class="bg"><img src="{rel}assets/img/{img}" alt=""></div>'
    else:
        bg = f'<div class="bg typo"><span>{word or ""}</span></div>'
    crumb = " ".join(f'<a href="{rel}{h}">{t}</a> <span>/</span>' for t, h in crumbs)
    here = re.sub(r"<[^>]+>", "", title_html)
    return f'''<section class="phero grain{' has-reel' if side else ''}">
  {bg}{side}
  <div class="content">
    <div class="crumbs">{crumb} <span>{here}</span></div>
    <h1 data-split>{title_html}</h1>
    <p class="lead" data-reveal>{lead}</p>
    {('<div class="ctas" data-reveal>' + ctas + '</div>') if ctas else ''}
  </div>
</section>
'''

def ba(rel, key, cap, idx):
    return f'''<div class="ba" data-reveal style="aspect-ratio:{RATIO[key]}">
  <img class="after" src="{rel}assets/img/{key}-after.jpg" alt="After: {html.escape(cap)}" loading="lazy">
  <img class="before" src="{rel}assets/img/{key}-before.jpg" alt="Before: {html.escape(cap)}" loading="lazy">
  <div class="scan"></div>
  <div class="grip"><svg viewBox="0 0 24 24"><path d="M8 6l-5 6 5 6"/></svg>Drag<svg viewBox="0 0 24 24"><path d="M16 6l5 6-5 6"/></svg></div>
  <span class="cap">{cap}</span>
  <button class="full" type="button" data-image="{rel}assets/img/{key}-full.jpg" data-title="{html.escape(cap)}" aria-label="View the full photo"><svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></button>
  <input type="range" min="0" max="100" value="50" id="ba-{key}-{idx}" aria-label="Compare before and after: {html.escape(cap)}">
</div>'''

def reel(rel, src, poster, title, text):
    return f'''<div class="reel" data-reveal>
  <div class="phone" data-video="{rel}assets/video/{src}" data-poster="{rel}assets/img/{poster}" data-title="{html.escape(title)}" role="button" tabindex="0" aria-label="Play: {html.escape(title)}">
    <video muted loop playsinline preload="metadata" poster="{rel}assets/img/{poster}" src="{rel}assets/video/{src}" data-reel></video>
    <div class="ply"><span>{PLAY}</span><b>Watch</b></div>
  </div>
  <p><b>{title}</b>{text}</p>
</div>'''

def visit(rel, title_html="Trimgate Street,<br><em>Navan.</em>", lead="Walk in from the town centre, or book online and we will have your room ready. Gift vouchers are available for every treatment on the menu."):
    return f'''<section class="visit">
  <div class="card">
    <div>
      <p class="eyebrow">Visit us</p>
      <h2 data-split>{title_html}</h2>
      <p class="lead" data-reveal>{lead}</p>
      <div class="ctas" data-reveal><a class="btn btn-lime" {BOOK}>Book online {ARROW}</a><a class="btn btn-ghost-light" href="{MAPS}" target="_blank" rel="noopener">Get directions</a></div>
    </div>
    <div class="details" data-reveal>
      <div><span>Address</span><div><strong>8 Trimgate Street, Townparks</strong><small>Navan, Co. Meath, C15 DHE9</small></div></div>
      <div><span>Phone</span><div><strong>{TEL}</strong><button class="copy" type="button" data-copy="046 906 0333">Copy</button><small>Call, or book online any time</small></div></div>
      <div><span>Email</span><div><strong class="em">{MAIL}</strong><small>For bookings and questions</small></div></div>
      <div><span>Hours</span><div>{hours_list()}<small>Closed Mondays. Late evenings Thursday and Friday</small></div></div>
      <div><span>Online</span><div><strong><a {BOOK}>Book a treatment</a></strong><small>Or an online consultation</small></div></div>
    </div>
  </div>
</section>
'''

def tcard(rel, t):
    pic = f'<img src="{rel}assets/img/{t["img"]}" alt="" loading="lazy">' if t.get("img") else t["title"][0]
    new = ' <i style="font-style:normal;font-family:var(--sans);font-size:10px;letter-spacing:.2em;color:var(--coral);vertical-align:middle">NEW</i>' if t.get("new") else ""
    return f'''<a class="tcard" href="{rel}{turl(t)}" data-reveal>
  <div class="pic">{pic}</div>
  <div><h3>{t["title"]}{new}</h3><p>{t["short"]}</p></div>
  <span class="arrow"><svg viewBox="0 0 16 16"><path d="M2 8h11M9 4l4 4-4 4"/></svg></span>
</a>'''

# ---------------------------------------------------------------- pages
def home():
    rel = ""
    cards = ""
    strip = [
        ("Skin Treatments", "CACI facelift, Alumier peels, IPL and microneedling.", "ph-peel.jpg", "treatments/index.html#skin", ["CACI", "Peels", "IPL"]),
        ("Medical Grade Laser", "Hair removal, rejuvenation and thread veins.", "ph-laser.jpg", "laser/index.html", ["Hair removal", "Thread veins"]),
        ("Body Treatments", "Venus Legacy contouring, cellulite and skin tightening.", "ph-contour.jpg", "treatments/body-contouring.html", ["Venus Legacy", "Cellulite"]),
        ("Non Surgical", "CACI facelift, microneedling and Idenel for lift without surgery.", "ph-caci.jpg", "treatments/caci-non-surgical-facelift.html", ["CACI", "Microneedling"]),
        ("Massage", "Swedish, deep tissue, hot stone, Indian head and pregnancy.", "ph-massage.jpg", "treatments/massage.html", ["Hot stone", "Deep tissue"]),
        ("Beauty", "Nails, lashes, brows, tanning and waxing.", "ph-beauty.jpg", "treatments/index.html#beauty", ["Lashes", "Brows", "Nails"]),
    ]
    for i, (t, d, img, href, tags) in enumerate(strip):
        cards += f'''<a class="hcard" href="{href}"><img src="assets/img/{img}" alt="" loading="lazy"><span class="n">0{i+1}</span><span class="arrow"><svg viewBox="0 0 16 16"><path d="M2 8h11M9 4l4 4-4 4"/></svg></span><div><h3>{t}</h3><p>{d}</p><div class="tags">{"".join(f"<span>{x}</span>" for x in tags)}</div></div></a>'''
    cards += '''<a class="hcard cta" href="treatments/index.html"><div><h3>All 17 treatments</h3><p>Browse the full menu and book online.</p><div class="tags" style="justify-content:center"><span>View all</span></div></div></a>'''
    marquee = "".join(f"<span>{x}</span>" for x in ["Laser Hair Removal", "Microneedling", "Venus Legacy", "Lumenis M22 IPL", "Hot Stone Massage", "Alumier MD Peels", "Idenel Liquid Microneedling", "Lashes & Brows", "Gift Vouchers"] * 2)
    results = "".join(ba(rel, k, c, i) for i, (k, c, _) in enumerate(RESULTS))
    reels = "".join(reel(rel, *r) for r in REELS)
    body = f'''<section class="hero grain">
  <div class="bgv"><video autoplay muted loop playsinline preload="auto" poster="assets/img/hero-poster.jpg" src="assets/video/hero.mp4" aria-label="Inside the clinic: an Alumier peel being prepared"></video></div>
  <div class="hero-frame" aria-hidden="true"><video muted loop playsinline preload="none" poster="assets/img/hero-poster.jpg" data-src="assets/video/hero.mp4"></video></div>
  <div class="content">
    <div>
      <p class="eyebrow">Medical aesthetic clinic · Navan</p>
      <h1><span class="line"><span class="inner">Clinical results.</span></span><span class="line"><span class="inner"><em>Real confidence.</em></span></span></h1>
    </div>
    <div class="side">
      <p data-reveal>Medical-grade skin treatments and laser hair removal, non-surgical and consultation-led, by certified specialists. Then unwind in our holistic spa, because feeling good matters as much as looking good does.</p>
      <div class="ctas" data-reveal><a class="btn btn-lime" {BOOK}>Book a treatment {ARROW}</a><a class="btn btn-ghost-light" href="treatments/index.html">Explore treatments</a></div>
      <a class="rating" data-reveal href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener" aria-label="4.9 stars from over 800 Google reviews"><span class="g">G</span><span class="stars" aria-hidden="true">★★★★★</span><span><b>4.9</b> · 800+ Google reviews</span></a>
    </div>
  </div>
  <div class="cue" aria-hidden="true"><i></i>Scroll</div>
</section>

{live_band(rel) if BLACK_FRIDAY else ""}
<div class="marquee" aria-hidden="true"><div class="track">{marquee}</div></div>
{bf_band("")}{xmas_gifts("")}

<section class="statement">
  <div class="inner">
    <p class="eyebrow" style="margin-bottom:34px">The Balance approach</p>
    <p class="big">Medical-grade technology for <em>skin</em> and <em>laser hair removal</em>, with non-surgical treatments you can feel confident about. Every plan starts with a consultation. And when your treatment is done, our holistic spa is here to help you switch off from everyday stress.</p>
    <div class="row" data-reveal><a class="link" href="about/index.html">Our story {ARROW}</a><a class="link" href="about/team.html">Meet the team {ARROW}</a></div>
  </div>
</section>

<section class="hstrip">
  <div class="pin">
    <div class="head"><div><p class="eyebrow">Treatments</p><h2 data-split>Everything your skin and body asks for.</h2></div><p data-reveal style="max-width:36ch;color:var(--ink-2)">Six specialisms, one expert team. Every treatment starts with a consultation so the plan fits you.</p></div>
    <div class="track">{cards}</div>
  </div>
</section>

<section class="sec dark" id="feature">
  <div class="split">
    <div class="img reveal-img"><img src="assets/img/ph-contour.jpg" alt="Venus Legacy radio-frequency treatment on the thigh" loading="lazy"></div>
    <div>
      <p class="eyebrow">Signature · Venus Legacy</p>
      <h2 data-split>Contour, tighten, <em>smooth.</em></h2>
      <p class="lead" data-reveal>Multi-polar radio frequency and pulsed electromagnetic fields warm the deeper layers of skin, boost collagen and reduce the look of cellulite. No downtime, no needles.</p>
      <div class="list" data-reveal>
        <div><span>Facial skin tightening</span><span>Face &amp; neck</span></div>
        <div><span>Cellulite reduction</span><span>Thighs &amp; glutes</span></div>
        <div><span>Body contouring</span><span>Abdomen &amp; arms</span></div>
      </div>
      <div class="ctas" data-reveal><a class="btn btn-lime" href="treatments/body-contouring.html">Body contouring {ARROW}</a><a class="btn btn-ghost-light" href="treatments/what-is-cellulite.html">What is cellulite?</a></div>
    </div>
  </div>
  <div class="bigword" aria-hidden="true">Legacy</div>
</section>

<section class="sec" id="results">
  <div class="sec-head"><div><p class="eyebrow">Real results</p><h2 data-split>Drag the scan to see the difference.</h2></div><p data-reveal>Clients of Balance, photographed in clinic. Results vary from person to person, so we always start with a consultation.</p></div>
  <div class="ba-grid">{results}</div>
  <div style="display:flex;justify-content:center;margin-top:48px" data-reveal><a class="btn btn-moss" href="results/index.html">See all results {ARROW}</a></div>
</section>

<section class="sec sage" id="reels">
  <div class="sec-head"><div><p class="eyebrow">Inside the clinic</p><h2 data-split>See it in motion.</h2></div><p data-reveal>Short clips from the treatment rooms. Tap any one to watch it full size with sound.</p></div>
  <div class="reel-row">{reels}</div>
</section>

<section class="reviews" id="reviews">
  <div class="num">0.0</div>
  <div class="stars" aria-hidden="true">{"".join('<svg viewBox="0 0 24 24"><path d="M12 2.5l2.9 6.2 6.8.8-5 4.7 1.3 6.8L12 17.7 5.9 21l1.3-6.8-5-4.7 6.8-.8z"/></svg>' for _ in range(5))}</div>
  <h2>Rated by <b data-count>0</b> clients on Google</h2>
  <p class="sub">The highest-rated clinic of its kind in Meath, built review by review. Read what people say in their own words.</p>
  {review_cards()}
  <div class="ctas"><a class="btn btn-moss" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">Read all the reviews</a><a class="btn btn-ghost" {BOOK}>Book now</a></div>
  <div class="pillars">
    <div class="pillar" data-reveal><div class="ic"><svg viewBox="0 0 48 48"><path d="M10 38C14 18 26 10 40 8c-2 14-10 26-30 30z"/><path d="M12 36c6-8 14-14 22-20"/></svg></div><h3>Relax</h3><p>Massage, warm towels and time that is only yours.</p></div>
    <div class="pillar" data-reveal><div class="ic"><svg viewBox="0 0 48 48"><circle cx="24" cy="24" r="3.5"/><ellipse cx="24" cy="12" rx="4" ry="8"/><ellipse cx="24" cy="36" rx="4" ry="8"/><ellipse cx="12" cy="24" rx="8" ry="4"/><ellipse cx="36" cy="24" rx="8" ry="4"/></svg></div><h3>Rejuvenate</h3><p>Laser, peels and microneedling that work with your skin.</p></div>
    <div class="pillar" data-reveal><div class="ic"><svg viewBox="0 0 48 48"><circle cx="24" cy="24" r="18"/><circle cx="24" cy="17" r="2.5"/><circle cx="24" cy="31" r="2.5"/></svg></div><h3>Rebalance</h3><p>A plan built around you, reviewed as your skin changes.</p></div>
    <div class="pillar" data-reveal><div class="ic"><svg viewBox="0 0 48 48"><path d="M24 4l4.5 11 11.5 1.5-8 8 2 11.5L24 30.5 14 36l2-11.5-8-8L19.5 15z"/><circle cx="24" cy="24" r="2"/></svg></div><h3>Retreat</h3><p>A calm room on a busy street, minutes from everything.</p></div>
  </div>
</section>
{visit(rel)}'''
    return page(rel, "Balance Clinic Navan | Laser Hair Removal, Skin & Beauty Clinic", "Beauty and medical aesthetic clinic in Navan, Co. Meath. Medical-grade laser hair removal, skin treatments, body contouring, massage and beauty. Rated 4.9 by over 800 Google reviewers.", "home", body, show_intro=True)

def treatments_index():
    rel = "../"
    groups = ""
    for key, name, desc in GROUPS:
        cards = "".join(tcard(rel, t) for t in T if t["group"] == key)
        groups += f'''<section class="tgroup" id="{key}"><div class="inner"><div><h2 data-split><small>{name}</small>{name.split()[0]} <em style="font-style:italic;color:var(--moss)">{" ".join(name.split()[1:])}</em></h2><p class="tp" data-reveal>{desc}</p></div><div class="tlist">{cards}</div></div></section>'''
    body = phero(rel, [("Home", "index.html")], "Treatments", "Seventeen treatments across body, skin and beauty, each starting with a consultation.", img="ph-facial.jpg",
                 ctas=f'<a class="btn btn-lime" {BOOK}>Book a treatment {ARROW}</a><a class="btn btn-ghost-light" href="{rel}price-list.html">Price list</a>')
    body += groups + visit(rel)
    return page(rel, "Beauty, Skin & Laser Treatments in Navan | Balance Clinic", "Laser hair removal, skin, body and beauty treatments at Balance Clinic Spa Beauty, Trimgate Street, Navan, Co. Meath.", "treatments", body)

def brand_block(rel, b):
    """A product brand panel on a treatment page. Shows the brand's logo file if one is in assets/img, otherwise its name set in type."""
    if not b: return ""
    import glob
    f = sorted(glob.glob(f"assets/img/{b['logo']}.*"))
    mark = f'<img src="{rel}{f[0]}" alt="{b["name"]}">' if f else f'<b>{b["name"]}</b>'
    return f'<div class="brandbox" data-reveal><div class="mk">{mark}<span>{b["line"]}</span></div><p>{b["note"]}</p></div>'

def treatment_page(t):
    rel = "../"
    gname = dict((g[0], g[1]) for g in GROUPS)[t["group"]]
    title = t["title"].replace(t["em"], f'<em>{t["em"]}</em>', 1) if t["em"] in t["title"] else t["title"]
    prose = "".join(f"<p>{p}</p>" for p in t["body"])
    benefits = "".join(f"<li>{b}</li>" for b in t["benefits"])
    steps = "".join(f"<div><div><b>{a}</b>{b}</div></div>" for a, b in t["steps"])
    facts = "".join(f"<div><span>{a}</span><span>{b}</span></div>" for a, b in t["facts"])
    faqs = "".join(f"<details><summary>{q}<i></i></summary><div class=\"a\">{a}</div></details>" for q, a in t["faqs"])
    media = ""
    if t.get("video"):
        v, p, cap = t["video"]
        media = f'<div class="media" data-video="{rel}assets/video/{v}" data-poster="{rel}assets/img/{p}" data-title="{html.escape(cap)}" role="button" tabindex="0" aria-label="Play video: {html.escape(cap)}"><video muted loop playsinline preload="metadata" poster="{rel}assets/img/{p}" src="{rel}assets/video/{v}" data-reel></video><div class="ply"><span>{PLAY}</span></div></div>'
    elif t.get("compare"):
        cap = dict((k, c) for k, c, _ in RESULTS)[t["compare"]]
        media = ba(rel, t["compare"], cap, 0)
    related = [x for x in T if x["group"] == t["group"] and x["slug"] != t["slug"]][:3]
    if len(related) < 3: related += [x for x in T if x["group"] != t["group"]][:3 - len(related)]
    rel_cards = "".join(tcard(rel, x) for x in related)
    body = phero(rel, [("Home", "index.html"), ("Treatments", "treatments/index.html"), (gname, f"treatments/index.html#{t['group']}")], title, t["intro"], img=t.get("img"), word=t["em"], video=t.get("hero_video"),
                 ctas=f'<a class="btn btn-lime" {BOOK}>Book {t["title"] if len(t["title"]) < 20 else "now"} {ARROW}</a><a class="btn btn-ghost-light" {BOOK}>Ask a question</a>')
    body += f'''<section class="tbody"><div class="inner">
  <div class="prose">
    {brand_block(rel, t.get("brand"))}<h2 data-split>About the treatment</h2>{prose}
    <h2 data-split>Good for</h2><ul data-reveal>{benefits}</ul>
    <h2 data-split>What to expect</h2><div class="steps" data-reveal>{steps}</div>
  </div>
  <aside class="aside">
    <div class="box" data-reveal><h3>Book {t["title"] if len(t["title"]) < 26 else "this treatment"}</h3><p>Every course starts with a consultation. Book online or call {TEL}.</p><a class="btn btn-lime" {BOOK}>Book now {ARROW}</a></div>
    <div class="facts" data-reveal>{facts}</div>
    {media}
  </aside>
</div></section>
<section class="sec" style="padding-top:0"><div class="faq"><h2 data-split>Questions, answered.</h2><div data-reveal>{faqs}</div></div></section>
<section class="related"><div class="inner"><h2 data-split>You may also like</h2><div class="row">{rel_cards}</div></div></section>
{visit(rel)}'''
    return page(rel, (f"{t['name']} | Balance Clinic Navan" if t["name"].endswith("?") else f"{t['name']} in Navan | Balance Clinic Spa Beauty"), t["name"].rstrip("?") + " at Balance Clinic, Navan, Co. Meath. " + html.unescape(t["short"]), "treatments", body)

def results():
    rel = "../"
    cards = "".join(ba(rel, k, c, i) for i, (k, c, _) in enumerate(RESULTS))
    reels = "".join(reel(rel, *r) for r in REELS)
    body = phero(rel, [("Home", "index.html")], "Real <em>results.</em>", "Clients of Balance, photographed in clinic before and after treatment. Drag the scan line across each photo, or open the full picture.", img="rosacea-after.jpg",
                 ctas=f'<a class="btn btn-lime" {BOOK}>Book a consultation {ARROW}</a><a class="btn btn-ghost-light" href="{rel}treatments/index.html">All treatments</a>')
    body += f'''<section class="sec"><div class="sec-head"><div><p class="eyebrow">Before &amp; after</p><h2 data-split>Drag the scan to compare.</h2></div><p data-reveal>Results vary from person to person. Every plan starts with a consultation so we can tell you what to expect.</p></div><div class="ba-grid wide">{cards}</div></section>
<section class="sec sage"><div class="sec-head"><div><p class="eyebrow">In motion</p><h2 data-split>From the treatment rooms.</h2></div><p data-reveal>Tap any clip to watch it full size with sound.</p></div><div class="reel-row">{reels}</div></section>
<section class="reviews"><div class="num">0.0</div><div class="stars" aria-hidden="true">{"".join('<svg viewBox="0 0 24 24"><path d="M12 2.5l2.9 6.2 6.8.8-5 4.7 1.3 6.8L12 17.7 5.9 21l1.3-6.8-5-4.7 6.8-.8z"/></svg>' for _ in range(5))}</div><h2>Rated by <b data-count>0</b> clients on Google</h2><p class="sub">Read what people say in their own words.</p>{review_cards()}<div class="ctas"><a class="btn btn-moss" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">Read the reviews</a></div></section>
{visit(rel)}'''
    return page(rel, "Before & After Results | Balance Clinic Navan", "Real before and after photos of skin, laser and body treatments at Balance Clinic Spa Beauty in Navan, Co. Meath.", "results", body)

def about():
    rel = "../"
    body = phero(rel, [("Home", "index.html")], "Clinic, spa and <em>beauty.</em>", "One address on Trimgate Street where medical-grade technology meets a spa that knows how to slow you down.", img="clinic-room.jpg")
    body += f'''<section class="statement"><div class="inner"><p class="eyebrow" style="margin-bottom:34px">Our story</p><p class="big">Balance started with a simple idea: treatments that <em>work</em>, delivered by people who <em>care</em>, in a room you never want to leave.</p></div></section>
<section class="sec dark"><div class="sec-head"><div><p class="eyebrow">What we stand for</p><h2 data-split>Three promises.</h2></div></div>
  <div class="values">
    <div class="value" data-reveal><b>01</b><h3>Honest advice</h3><p>If a treatment will not help you, we say so. Every plan starts with a consultation and a conversation.</p></div>
    <div class="value" data-reveal><b>02</b><h3>Medical grade</h3><p>Lumenis Stellar M22, Venus Legacy, Alumier MD and Dermalogica professional. Technology chosen for results, not trends.</p></div>
    <div class="value" data-reveal><b>03</b><h3>Time to breathe</h3><p>Warm towels, quiet rooms and therapists who never rush. The spa side of Balance is not an afterthought.</p></div>
  </div>
  <div class="bigword" aria-hidden="true">Balance</div>
</section>
<section class="sec"><div class="split">
  <div><p class="eyebrow">By the numbers</p><h2 data-split>Rated <em>4.9</em> by more than 800 people.</h2><p class="lead" data-reveal>We are the highest-rated clinic of our kind in Meath, and every review was written by a client who sat in one of our rooms.</p><div class="ctas" data-reveal><a class="btn btn-moss" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">Read the reviews</a><a class="btn btn-ghost" href="{rel}about/team.html">Meet the team {ARROW}</a></div></div>
  <div class="img reveal-img" style="aspect-ratio:4/3"><img src="{rel}assets/img/clinic-room.jpg" alt="A treatment room at Balance Clinic, Navan" loading="lazy"></div>
</div></section>
{visit(rel)}'''
    return page(rel, "About Us | Beauty Clinic & Spa in Navan | Balance Clinic", "Balance Clinic Spa Beauty on Trimgate Street, Navan: a medical aesthetic clinic and holistic spa, rated 4.9 by over 800 Google reviewers.", "about", body)

def team():
    rel = "../"
    members = [("Clinic Director", "Leads the clinic and consults on advanced skin and laser treatments."), ("Senior Skin Therapist", "Alumier MD, Dermalogica, microneedling and IPL."), ("Laser Specialist", "Medical-grade laser hair removal and thread vein removal."), ("Massage Therapist", "Swedish, deep tissue, hot stone and pregnancy massage."), ("Beauty Therapist", "Lashes, brows, nails and waxing."), ("Body Specialist", "Venus Legacy contouring and skin tightening."), ("Front of House", "The first voice you hear and the person who finds you the right slot."), ("Online Consultations", "Answers your questions before you visit.")]
    cards = "".join(f'<div class="member" data-reveal><div class="pic">{r.split()[0][0]}</div><div class="txt"><h3>{r}</h3><p>{d}</p></div></div>' for r, d in members)
    body = phero(rel, [("Home", "index.html"), ("About", "about/index.html")], "Meet the <em>team.</em>", "Trained, certified and genuinely kind. The people who make Balance what it is.", word="Team")
    body += f'<section class="sec"><div class="sec-head"><div><p class="eyebrow">Our people</p><h2 data-split>Expert hands.</h2></div><p data-reveal>Every therapist is certified on the technology they use and keeps training as it moves on.</p></div><div class="team">{cards}</div></section>{visit(rel)}'
    return page(rel, "Meet the Team | Balance Clinic Navan", "The therapists and specialists at Balance Clinic Spa Beauty, Navan.", "about", body)

def price_list():
    rel = ""
    chips = price_chips(rel, "all")
    secs = ""
    for sid, title, groups in PRICES:
        t_esc = html.escape(title, quote=False)
        secs += f'<div class="psec" id="p-{sid}"><div class="psec-head"><h2 data-split>{t_esc}</h2><span>{pcount(groups)} treatments</span></div><div class="pgrid{" one" if len(groups) == 1 else ""}">{pgroups_html(groups, title)}</div></div>'
    lg = "".join(f'<div class="pgroup" data-reveal><h3>{a["name"]} · {label.replace("For ", "").lower()}</h3>{ltable(a, label)}</div>' for gid, label, areas in LASER for a in areas)
    secs += f'<div class="psec" id="p-laser"><div class="psec-head"><h2 data-split>Laser hair removal</h2><span>1, 3, 6 or 10 sessions</span></div><div class="pgrid">{lg}</div></div>'
    body = phero(rel, [("Home", "index.html")], "Price <em>list.</em>", "Every treatment and price in one place. Search for a treatment, or tap a category above the list to see just those prices.", word="Prices",
                 ctas=f'<a class="btn btn-lime" {BOOK}>Book a treatment {ARROW}</a><a class="btn btn-ghost-light" href="shop/gift-vouchers.html">Gift vouchers</a>')
    body += f'''<section class="sec price-sec">
  <div class="pbar"><nav class="pchips" aria-label="Price list sections">{chips}</nav>
    <label class="psearch"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input id="price-search" type="search" placeholder="Search treatments" aria-label="Search treatments" autocomplete="off"></label></div>
  {secs}
  <p class="pempty" hidden>No treatments match that search. Try a shorter word, or call {TEL}.</p>
  <div class="pnote">All prices are in euro. Prices are confirmed at booking and at consultation. Call {TEL} for a quote on a course or a package.</div>
</section>{visit(rel)}'''
    return page(rel, "Price List | Beauty Clinic Navan | Balance Clinic", "Prices for laser hair removal, skin treatments, body contouring, waxing, massage and beauty at Balance Clinic Spa Beauty, Navan, Co. Meath.", "prices", body)

def shop():
    rel = "../"
    body = phero(rel, [("Home", "index.html")], "The <em>shop.</em>", "Gift vouchers, seasonal offers and the professional skincare we use in clinic.", word="Shop")
    body += bf_band(rel, compact=True) + xmas_gifts(rel)
    body += f'''<section class="sec"><div class="shop-grid">
  <a class="voucher" href="{rel}shop/gift-vouchers.html" data-reveal><div><b>Gift vouchers</b><p>Any amount, any treatment. Posted or emailed the same day.</p></div><span class="link">Buy a voucher {ARROW}</span></a>
  <a class="voucher alt" href="{rel}shop/january-sale.html" data-reveal><div><b>January sale</b><p>Our biggest savings of the year on courses and packages.</p></div><span class="link">See the offers {ARROW}</span></a>
  <a class="voucher blush" href="https://eu.alumiermd.com?code=661300D1" target="_blank" rel="noopener" data-reveal><div><b>Skincare</b><p>Alumier MD, Dermalogica and Elemis, available from the clinic.</p></div><span class="link">Shop skincare {ARROW}</span></a>
</div></section>{visit(rel)}'''
    return page(rel, "Shop & Gift Vouchers | Balance Clinic Navan", "Gift vouchers, offers and skincare from Balance Clinic Spa Beauty, Navan, Co. Meath.", "shop", body)

# Google reviews shown on the site (text exactly as the clients wrote it, with spacing tidied).
REVIEWS = [
    ("Abdul Aziz", "Laser hair removal", "I had a wonderful experience at Balance Clinic for my first laser hair removal session! Pauline was lovely, welcoming, and very professional. Georgina carried out my treatment with great care and made me feel completely comfortable throughout. The service was excellent from start to finish. I would highly recommend Balance Clinic to anyone considering laser hair removal!"),
    ("Nina Molloy", "Waxing & laser consultation", "I recently had an appointment with Saidhbhin. I have to say between the waxing appointment and the laser consultation she was exceptionally professional and had a lovely calming attitude. With that I booked in for laser hair removal with her and looking forward to my first session. I can highly recommend Balance Clinic Spa Beauty. Definite 5 star service."),
    ("Jamie McGarry", "Massage", "Was in with Saidhbhin, amazing at what she does and such a lovely woman, had great chat while getting my massage, was my first time going and what an amazing experience, highly recommend, and I'll be back soon 😊😊"),
    ("Patricia Gibney", "Beauty treatment", "Saidhbhin was my therapist and she strikes the perfect balance between being warm but also fully professional. I'll definitely be back. Thank you."),
]
def review_cards():
    star = '<svg viewBox="0 0 24 24"><path d="M12 2.5l2.9 6.2 6.8.8-5 4.7 1.3 6.8L12 17.7 5.9 21l1.3-6.8-5-4.7 6.8-.8z"/></svg>'
    cards = "".join(f'<figure class="rv" data-reveal><div class="rv-stars" aria-label="5 out of 5 stars">{star * 5}</div><blockquote>{html.escape(t)}</blockquote>'
                    f'<figcaption><b>{html.escape(n)}</b><span>{html.escape(w)} · Google review</span></figcaption></figure>' for n, w, t in REVIEWS)
    return f'<div class="rv-grid">{cards}</div>'

def bf_bar(rel):
    """The thin bar above the header: Black Friday, or Christmas (which switches to the voucher special during its dates)."""
    if BLACK_FRIDAY:
        return (f'<a class="promo" id="promo" href="{rel}shop/offers.html">'
                f'<b>Black Friday</b><span class="pm-long">Up to 80% off laser, plus skin, body and spa offers</span><span class="pm-short">Up to 80% off laser</span><u>Shop now</u></a>\n')
    if OFFER_SEASON == "christmas":
        v = VOUCHER_SPECIAL
        return (f'<a class="promo" id="promo" href="{rel}shop/offers.html" data-vs-href="{rel}shop/gift-vouchers.html" data-from="{v["start"]}" data-to="{v["end"]}">'
                f'<b>Christmas</b><span class="pm-long">Christmas specials and gift ideas, from €85</span><span class="pm-short">Christmas specials</span><u>Shop now</u></a>\n'
                f'<script>(function(){{var a=document.getElementById("promo"),n=Date.now();if(n>=Date.parse(a.dataset.from)&&n<Date.parse(a.dataset.to)){{a.href=a.dataset.vsHref;'
                f'a.innerHTML="<b>{v["label"]}</b><span class=pm-long>{v["long"]}</span><span class=pm-short>{v["short"]}</span><u>Buy now</u>";}}}})()</script>\n')
    return ""

def voucher_special(rel, cls=""):
    """A voucher-special notice that only shows between VOUCHER_SPECIAL's dates."""
    v = VOUCHER_SPECIAL
    return (f'<div class="vspecial{(" " + cls) if cls else ""}" data-from="{v["start"]}" data-to="{v["end"]}" hidden><b>{v["label"]}</b><span>{v["long"]}.</span><a {VSTORE}>Buy a voucher {ARROW}</a></div>'
            f'<script>document.querySelectorAll(".vspecial").forEach(function(e){{var n=Date.now();if(n>=Date.parse(e.dataset.from)&&n<Date.parse(e.dataset.to))e.hidden=false;}})</script>')

def xmas_pop(rel):
    """Small 'Christmas Gift Ideas' reminder that slides up after a few seconds. Closes for the rest of the visit."""
    if OFFER_SEASON != "christmas": return ""
    return (f'<aside class="xpop" id="xpop" role="dialog" aria-label="Christmas gift ideas" hidden>'
            f'<button class="xpop-x" type="button" aria-label="Close">×</button>'
            f'<span class="xpop-k">🎁 Christmas</span><b>Christmas Gift Ideas</b>'
            f'<p>Gift vouchers from €25, emailed instantly, plus our Christmas specials from €85.</p>'
            f'<div class="xpop-ctas"><a class="xpop-go" href="{rel}shop/offers.html">See gift ideas {ARROW}</a><a class="xpop-v" {VSTORE}>Buy a voucher</a></div></aside>\n')

def xmas_gifts(rel):
    """Small 'Christmas gift ideas' strip (home, shop, vouchers) while the Christmas offers are on."""
    if OFFER_SEASON != "christmas": return ""
    ideas = [("Gift voucher", "Any amount, any treatment. Emailed instantly.", "From €25", f'href="{VOUCHER_STORE}" target="_blank" rel="noopener"'),
             ("The Christmas Skin Prep", "Custom facial with LED therapy.", "€85", f'href="{rel}shop/offers.html#offers"'),
             ("Christmas Party Prep", "Spray tan, BIAB & shellac toes.", "€90", f'href="{rel}shop/offers.html#offers"'),
             ("The Winter Warmer", "Hot stone massage & Venus face.", "€179", f'href="{rel}shop/offers.html#offers"')]
    cards = "".join(f'<a class="xg" {h}><b>{t}</b><span>{d}</span><em>{p}</em></a>' for t, d, p, h in ideas)
    return f'''<section class="xgifts" aria-labelledby="xg-h"><div class="inner">
  <div class="xg-head"><p class="eyebrow">Christmas</p><h2 id="xg-h">Christmas gift <em>ideas.</em></h2>{voucher_special(rel)}</div>
  <div class="xg-row">{cards}</div>
  <a class="link" href="{rel}shop/offers.html">See all Christmas specials {ARROW}</a>
</div></section>'''

# "Black Friday offers NOW LIVE" story video on the home page. Removes itself at LIVE_UNTIL (Irish time; UTC in winter).
LIVE_UNTIL = "2026-12-01T00:00:00Z"   # midnight at the end of Monday 30 November 2026
def live_band(rel):
    return f'''<section class="live" id="live" data-until="{LIVE_UNTIL}" aria-labelledby="live-h">
  <script>(function(){{var s=document.getElementById('live');if(Date.now()>=Date.parse(s.getAttribute('data-until')))s.remove();}})()</script>
  <div class="live-in">
    <a class="live-vid" href="{rel}shop/offers.html" aria-label="Black Friday offers now live: see the offers">
      <video autoplay muted loop playsinline preload="metadata" poster="{rel}assets/img/bf-live-poster.jpg" src="{rel}assets/video/bf-live.mp4"></video>
      <span class="live-go">Shop the offers <b aria-hidden="true">→</b></span>
    </a>
    <div class="live-txt">
      <span class="live-pill"><i></i>Now live</span>
      <h2 id="live-h">Black Friday <em>offers.</em></h2>
      <p>Up to 80% off laser hair removal, plus our best prices of the year on IPL, Venus Legacy, CACI, peels and spa treatments. Buy online today.</p>
      <a class="live-btn" href="{rel}shop/offers.html">See all offers <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
    </div>
  </div>
</section>'''

def bf_band(rel, compact=False):
    """Dark Black Friday banner for the home and shop pages."""
    if not BLACK_FRIDAY: return ""
    chips = "".join(f'<li><s>€{v}</s><b>€{p}</b></li>' for v, p in BF_DEALS)
    return f'''<section class="bf-band{" compact" if compact else ""}" aria-labelledby="bf-band-h">
  <div class="bf-glow" aria-hidden="true"></div>
  <div class="inner">
    <div><p class="eyebrow">Limited time · For that someone special</p><h2 id="bf-band-h" data-split>Black Friday<br><em>gift vouchers.</em></h2></div>
    <div class="bf-side" data-reveal>
      <p>Up to 80% off laser hair removal courses, our best prices on IPL, Venus Legacy, CACI and peels, and up to {bf_off()}% off gift vouchers. Treat someone, or treat yourself.</p>
      <ul class="bf-chips" aria-label="Black Friday prices">{chips}</ul>
      <div class="ctas" style="margin-top:0"><a class="btn btn-lime" href="{rel}shop/offers.html">See all Black Friday offers {ARROW}</a><a class="btn btn-ghost-light" href="{rel}shop/gift-vouchers.html#black-friday">Gift vouchers</a></div>
    </div>
  </div>
</section>'''

def bf_cards(rel):
    if not BLACK_FRIDAY: return ""
    logo = f'<img src="{rel}assets/img/logo-white.png" alt="" loading="lazy">'
    cards = ""
    for v, p in BF_DEALS:
        cards += (f'<article class="bf-card" data-reveal><div class="bf-face">'
                  f'<b class="bf-val">€{v}</b><span class="bf-k">Gift voucher</span><span class="bf-bf">Black<br>Friday</span>'
                  f'<span class="bf-price">€{p}</span><span class="bf-only">Only</span><span class="bf-logo">{logo}</span></div>'
                  f'<div class="bf-foot"><span>Save €{v - p}</span>'
                  f'<a class="bf-add" {VSTORE} aria-label="Buy a €{v} Black Friday gift voucher for €{p}"><span class="a">Buy voucher</span></a></div></article>')
    return f'''<section class="sec bf-sec" id="black-friday">
  <div class="sec-head"><div><p class="eyebrow">For that someone special</p><h2 data-split>Black <em>Friday.</em></h2></div><p data-reveal>Our biggest voucher offer of the year: up to {bf_off()}% off, for any treatment. Each voucher carries its full value and is emailed to you instantly, ready to print or forward.</p></div>
  <div class="bf-grid">{cards}</div>
  <div class="bf-more" data-reveal><a class="btn btn-moss" {VSTORE}>Buy gift vouchers {ARROW}</a><p class="gnote">Vouchers carry their full face value and are good for any treatment. You buy them on our secure voucher store, and they are emailed to you straight away.</p></div>
</section>'''

def eur_amt(x):
    return f"€{x:,.2f}" if x != int(x) else f"€{int(x):,}"

def offer_buttons(oid, title, opts):
    """Add-to-basket buttons for one offer: one per option (Venus has two)."""
    out = ""
    for label, price, was in opts:
        iid = f"offer-{oid}" + (f"-{item_id(label)}" if len(opts) > 1 else "")
        name = f"{title} ({label.lower()})" if len(opts) > 1 else title
        out += (f'<div class="of-buy"><div class="of-price">{"<small>" + html.escape(label) + "</small>" if len(opts) > 1 else ""}<b>{eur_amt(price)}</b>{f"<s>{eur_amt(was)}</s>" if was else ""}</div>'
                f'<button class="bf-add" type="button" data-item="{iid}" data-name="{html.escape(name)}" data-group="" data-section="{OFFER_SETS[OFFER_SEASON]['section']}" data-detail="{html.escape(label)}" data-price="{price}" aria-pressed="false" aria-label="Add {html.escape(name)} to basket">'
                f'<span class="a">Add to basket</span><span class="d">In basket</span></button></div>')
    return out

def offers_page():
    rel = "../"
    S = OFFER_SETS[OFFER_SEASON]
    call = OFFER_CALL.replace("{TEL}", TEL)
    cards = ""
    for oid, img, title, opts, note in S["items"]:
        note = note.replace("{TEL}", TEL)
        if note.endswith("CALL"): note = (note[:-4].strip() + " " + call).strip()
        if note.endswith("BOOK"): note = note[:-4].strip() + f' <a class="of-shop" {BOOK}>Book online {ARROW}</a>'
        cards += (f'<article class="of-card" data-reveal><img src="{rel}assets/img/offers/{img}.jpg" alt="{html.escape(title)}" loading="lazy" width="800" height="1000">'
                  f'<div class="of-body"><h3>{html.escape(title)}</h3>{offer_buttons(oid, title, opts) if opts else ""}{f"<p class=of-note>{note}</p>" if note else ""}</div></article>')
    body = phero(rel, [("Home", "index.html"), ("Shop", "shop/index.html")], S["h1"], S["lead"], word=S["word"],
                 ctas=f'<a class="btn btn-lime" href="#offers">See the offers {ARROW}</a><a class="btn btn-ghost-light" href="{rel}shop/gift-vouchers.html">Gift vouchers</a>')
    body += f'''<section class="sec" id="offers">
  <div class="sec-head"><div><p class="eyebrow">{S["eyebrow"]}</p><h2 data-split>{S["h2"]}</h2></div><p data-reveal>Add an offer to your basket and pay securely online. We will call you within one working day to book your first appointment. Buying for someone else? Tell us who it is for at checkout.</p></div>
  <div class="of-grid">{cards}</div>
  <div class="of-terms" data-reveal><button class="btn btn-moss" type="button" data-basket-open>View basket {ARROW}</button>
    <p><b>Terms.</b> Offers are for a limited time and paid in full online. Courses are valid for 12 months from purchase. Every treatment starts with a consultation, and laser starts with a patch test. Offers cannot be combined with other discounts. Questions? Call {TEL}.</p></div>
</section>{visit(rel)}'''
    import json
    ld = {"@context": "https://schema.org", "@type": "OfferCatalog", "name": S["catalog"], "url": SITE + "/shop/offers", "seller": {"@id": SITE + "/#clinic"},
          "itemListElement": [{"@type": "Offer", "name": t, "price": f"{p_:.2f}", "priceCurrency": "EUR", "availability": "https://schema.org/InStock", "url": SITE + "/shop/offers",
                               "areaServed": "Navan, Co. Meath"} for _, _, t, opts, _ in S["items"] for _l, p_, _w in opts]}
    body += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + '</script>'
    return page(rel, S["seo_title"], S["seo_desc"], "offers", body)

def gift_vouchers():
    rel = "../"
    vopts = "".join(f'<a class="vopt" {VSTORE} aria-label="Buy a €{v} gift voucher"><b>€{v}</b></a>' for v in VOUCHERS)
    lead = (f"Black Friday: up to {bf_off()}% off gift vouchers. " if BLACK_FRIDAY else "") + "The present that is never the wrong size. Choose an amount or a specific treatment and we will do the rest."
    body = phero(rel, [("Home", "index.html"), ("Shop", "shop/index.html")], "Gift <em>vouchers.</em>", lead, word="Gift",
                 ctas=f'<a class="btn btn-lime" href="#black-friday">See Black Friday offers {ARROW}</a>' if BLACK_FRIDAY else "")
    body += bf_cards(rel) + xmas_gifts(rel)
    body += f'''<section class="sec"><div class="split">
  <div><p class="eyebrow">How it works</p><h2 data-split>Give someone an hour that is only theirs.</h2><p class="lead" data-reveal>Vouchers can be for any value or any treatment on the menu, from a massage to a course of laser. Buy online and the voucher is emailed to you straight away, ready to print or forward. Prefer a gift wallet? Call or drop in.</p>
    <div class="steps" data-reveal><div><div><b>Choose</b>An amount below, or a treatment from the price list.</div></div><div><div><b>Order</b>Pay securely on our voucher store, call {TEL} or drop into the clinic.</div></div><div><div><b>Deliver</b>Emailed to you instantly, or collected from the clinic, ready to give.</div></div></div>
    <div class="vbuy" data-reveal><p class="eyebrow">Choose an amount</p><div class="vopts">{vopts}</div><p class="gnote">Valid for five years and good for any treatment. Opens our secure voucher store.</p></div>
    <div class="ctas" data-reveal><a class="btn btn-lime" {VSTORE}>Buy a gift voucher {ARROW}</a><a class="btn btn-ghost" href="{rel}contact.html">Ask us</a></div></div>
  <div class="shop-grid" style="grid-template-columns:1fr;max-width:420px">
    <div class="voucher" data-reveal><div><b>Any amount</b><p>From a treat to a full course.</p></div></div>
    <div class="voucher alt" data-reveal><div><b>A treatment</b><p>Massage, facial, laser, lashes. You name it.</p></div></div>
  </div>
</div></section>{visit(rel)}'''
    return page(rel, "Gift Vouchers Navan | Balance Clinic Spa Beauty", ("Black Friday: up to %d%% off gift vouchers. " % bf_off() if BLACK_FRIDAY else "") + "Gift vouchers for any treatment at Balance Clinic Spa Beauty, Navan.", "vouchers", body)

def january_sale():
    rel = "../"
    body = phero(rel, [("Home", "index.html"), ("Shop", "shop/index.html")], "January <em>sale.</em>", "Every January we take our biggest savings of the year off courses and packages. Start the year with skin you are glad to see.", word="Sale")
    body += f'''<section class="sec"><div class="sale"><div><p class="eyebrow" style="color:var(--moss)">Limited time</p><h2 data-split>Courses, packages, savings.</h2><p class="lead" data-reveal style="color:var(--moss)">Laser courses, Venus Legacy packages, peel and microneedling courses and massage bundles. Offers run for the month of January, or while appointments last.</p><div class="ctas" data-reveal style="margin-top:28px"><a class="btn btn-moss" {BOOK}>Book a sale treatment {ARROW}</a><a class="btn btn-white" href="{rel}contact.html">Ask about an offer</a></div></div><div class="big" aria-hidden="true">Jan</div></div></section>{visit(rel)}'''
    return page(rel, "January Sale | Balance Clinic Navan", "January offers on courses and packages at Balance Clinic Spa Beauty, Navan.", "shop", body)

def form(rel, kind):
    opts = "".join(f'<option>{t["title"]}</option>' for t in T)
    typ = '<option value="treatment">Book a treatment</option><option value="consultation">Online consultation</option>' if kind == "book" else ""
    return f'''<form class="form" id="bookform" data-form method="post" action="https://api.web3forms.com/submit" novalidate>
  <input type="hidden" name="access_key" value="{WEB3FORMS_KEY}"><input type="hidden" name="subject" value="Balance Clinic website: {('booking request' if kind=='book' else 'message')}">
  <input type="hidden" name="from_name" value="Balance Clinic website"><input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
  {('<label>I would like to<select id="type" name="type">' + typ + '</select></label>') if typ else ''}
  <div class="row"><label>Name<input type="text" name="name" id="f-name" required autocomplete="name"></label><label>Phone<input type="tel" name="phone" id="f-phone" required autocomplete="tel"></label></div>
  <label>Email<input type="email" name="email" id="f-email" required autocomplete="email"></label>
  {('<div class="row"><label>Treatment<select name="treatment" id="f-treatment"><option>Not sure yet</option>' + opts + '</select></label><label>Preferred day and time<input type="text" name="preferred" id="f-pref" placeholder="e.g. Thursday evening"></label></div>') if kind=='book' else ''}
  {'<div class="bksum" data-basket-summary hidden></div><input type="hidden" name="basket" data-basket-field>' if kind=='book' else ''}
  <label>Message<textarea name="message" id="f-msg" placeholder="{'Anything we should know, or questions about the treatment.' if kind=='book' else 'How can we help?'}"></textarea></label>
  <div class="msg" hidden></div>
  <button class="btn btn-moss" type="submit">{'Send booking request' if kind=='book' else 'Send message'} {ARROW}</button>
  <p class="note">We confirm every request by phone or email. Or call {TEL}.</p>
</form>'''

def basket_page():
    rel = ""
    body = phero(rel, [("Home", "index.html"), ("Price List", "price-list.html")], "Your <em>basket.</em>", "Check your treatments, change quantities and continue to payment.", word="Basket")
    body += f'''<section class="sec bkpage-sec">
  <div class="bkpage">
    <div><div class="psec-head"><h2>Treatments</h2><span data-basket-label></span></div><div class="bk-list big" data-basket-list></div></div>
    <aside class="bk-card">
      <h3>Summary</h3>
      <div class="bk-lines" data-basket-lines></div>
      <div class="bk-total"><span>Total</span><b data-basket-total>€0</b></div>
      <p class="bk-note">After your order we call you to arrange your appointment. Laser courses start with a patch test.</p>
      <button class="btn btn-lime" type="button" data-checkout><span data-checkout-label>Continue to payment</span> {ARROW}</button>
      <p class="bk-secure"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>Secure payment by card, Apple Pay or Google Pay</p>
      <p class="bk-err" data-checkout-err role="alert" hidden></p>
      <div class="bk-pay" data-checkout-msg hidden><p>Online payment is being set up. For now, book your appointment online and pay at the clinic, or send us your basket and we will arrange it with you.</p><a class="btn btn-moss" {BOOK}>Book online {ARROW}</a><a class="btn btn-ghost" href="{rel}book/index.html">Send as a request</a></div>
      <p class="bk-terms">By paying you agree to our <a href="{rel}terms.html">terms and refund policy</a>.</p>
      <a class="bk-more" href="{rel}price-list.html">Add more treatments</a>
    </aside>
  </div>
</section>'''
    return page(rel, "Basket | Balance Clinic Navan", "Your basket at Balance Clinic Spa Beauty, Navan.", "basket", body)

def thank_you():
    rel = ""
    body = phero(rel, [("Home", "index.html")], "Thank <em>you.</em>", "Your order is in. Here is what happens next.", word="Thanks")
    body += f'''<section class="sec bkpage-sec">
  <div class="ty" data-order>
    <div class="ty-wait" data-order-wait><span class="spin" aria-hidden="true"></span><p>Confirming your payment…</p></div>
    <div class="ty-ok" data-order-ok hidden>
      <p class="eyebrow">Order <span data-order-no></span></p>
      <h2>Payment received.</h2>
      <p class="lead">Thank you<span data-order-name></span>. A receipt is on its way<span data-order-email></span>.</p>
      <div class="bk-card"><div class="bk-lines" data-order-lines></div><div class="bk-total"><span>Paid</span><b data-order-total></b></div></div>
      <div class="ty-voucher" data-order-voucher hidden><div><b>Your gift voucher is ready.</b><span>Print it, save it as a PDF or forward it. The link is also in your receipt email.</span></div><a class="btn btn-lime" data-order-voucher-link href="voucher.html">Open your voucher {ARROW}</a></div>
      <div class="steps"><div><div><b>Book your time</b>Pick a slot in our online booking now, or we will call you within one working day to arrange it.</div></div><div><div><b>Consultation</b>Your therapist checks the treatment is right for you. Laser starts with a patch test.</div></div><div><div><b>Your treatment</b>Arrive a few minutes early and we will look after the rest.</div></div></div>
      <div class="ctas"><a class="btn btn-moss" {BOOK}>Choose your time now {ARROW}</a><a class="btn btn-ghost" href="{rel}index.html">Back to home</a></div>
    </div>
    <div class="ty-no" data-order-no-pay hidden>
      <h2>We could not confirm a payment.</h2>
      <p class="lead">Nothing has been taken twice. If you completed a payment, your receipt email is your proof and we will be in touch. Otherwise your basket is still saved.</p>
      <div class="ctas"><a class="btn btn-moss" href="{rel}basket.html">Back to basket {ARROW}</a><a class="btn btn-ghost" href="tel:{PHONE_INTL}">Call {PHONE}</a></div>
    </div>
  </div>
</section>'''
    return page(rel, "Thank You | Balance Clinic Navan", "Your order at Balance Clinic Spa Beauty, Navan.", "basket", body)

def voucher_page():
    """The gift voucher a buyer receives: /voucher?s=… or the private link in their receipt. Filled in by the script below."""
    rel = ""
    body = phero(rel, [("Home", "index.html"), ("Gift vouchers", "shop/gift-vouchers.html")], "Your gift <em>voucher.</em>", "Print it, save it as a PDF, or forward this page. Show the code at the clinic to use it.", word="Gift")
    body += f'''<section class="sec vpage">
  <div class="v-wait" data-v-wait><span class="spin" aria-hidden="true"></span><p>Getting your voucher…</p></div>
  <div class="v-bar" data-v-bar hidden><button class="btn btn-moss" type="button" data-v-print>Print or save as PDF</button><button class="btn btn-ghost" type="button" data-v-share hidden>Share</button><span class="v-tip">To save on a phone: Print, then pinch out the preview and choose Save to Files or Share.</span></div>
  <p class="v-note" data-v-note hidden></p>
  <div class="v-list" data-v-list></div>
  <div class="v-none" data-v-none hidden><h2>We could not find this voucher.</h2><p class="lead">Check the link in your receipt email, or call us on {TEL} and we will send it again.</p></div>
</section>
<script>
(function () {{
  var root = document.querySelector('.vpage'), q = function (s) {{ return root.querySelector(s); }};
  var a = document.querySelector('.site-head .brand'), base = a ? a.href.replace(/index\\.html$/, '') : location.origin + '/';
  var p = new URLSearchParams(location.search), qs = p.get('s') ? 's=' + encodeURIComponent(p.get('s')) : 'o=' + encodeURIComponent(p.get('o') || '') + '&t=' + encodeURIComponent(p.get('t') || '');
  var esc = function (x) {{ return String(x).replace(/[&<>"']/g, function (c) {{ return {{ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }}[c]; }}); }};
  var day = function (iso) {{ return new Date(iso).toLocaleDateString('en-IE', {{ day: 'numeric', month: 'long', year: 'numeric' }}); }};
  function none() {{ q('[data-v-wait]').hidden = true; q('[data-v-none]').hidden = false; }}
  fetch(new URL('api/voucher?' + qs, base).href).then(function (r) {{ return r.ok ? r.json() : Promise.reject(); }}).then(function (d) {{
    q('[data-v-wait]').hidden = true; q('[data-v-bar]').hidden = false;
    if (navigator.share) {{ var sh = q('[data-v-share]'); sh.hidden = false; sh.onclick = function () {{ navigator.share({{ title: 'Balance Clinic gift voucher', url: location.href }}).catch(function () {{}}); }}; }}
    q('[data-v-print]').onclick = function () {{ window.print(); }};
    var note = q('[data-v-note]');
    if (d.cancelled) {{ note.hidden = false; note.textContent = 'This voucher was refunded and can no longer be used.'; }}
    else if (d.test) {{ note.hidden = false; note.textContent = 'Test order: this voucher is a sample and cannot be used.'; }}
    q('[data-v-list]').innerHTML = d.vouchers.map(function (v) {{
      return '<article class="gv' + (d.cancelled || d.test ? ' void' : '') + '">' +
        '<div class="gv-top"><img src="' + base + 'assets/img/logo-white.png" alt="Balance Clinic · Spa · Beauty"><span>Gift voucher</span></div>' +
        '<div class="gv-val"><small>€</small>' + v.value + '</div>' +
        '<div class="gv-who">' + (d.to ? '<p><span>For</span>' + esc(d.to) + '</p>' : '') + (d.from ? '<p><span>From</span>' + esc(d.from) + '</p>' : '') + '</div>' +
        (d.message ? '<p class="gv-msg">' + esc(d.message) + '</p>' : '') +
        '<div class="gv-foot"><div><span>Code</span><b>' + esc(v.code) + '</b></div><div><span>Valid until</span><b>' + day(d.expires) + '</b></div><div><span>Book</span><b>{PHONE} · balanceclinic.ie</b></div></div>' +
        '<p class="gv-terms">Good for any treatment at Balance Clinic, 8 Trimgate Street, Navan. Quote the code when you book. Not exchangeable for cash; treat it like cash.</p>' +
      '</article>';
    }}).join('');
  }}).catch(none);
}})();
</script>'''
    return page(rel, "Your Gift Voucher | Balance Clinic Navan", "Your Balance Clinic gift voucher.", "shop", body)

def policy(rel, title_html, lead, word, eyebrow, blocks, page_title, desc):
    body = phero(rel, [("Home", "index.html")], title_html, lead, word=word)
    inner = "".join(f"<h2>{h}</h2>" + "".join(f"<p>{x}</p>" for x in ps) for h, ps in blocks)
    body += f'<section class="article policy"><div class="inner"><p class="eyebrow">{eyebrow}</p>{inner}</div></section>'
    return page(rel, page_title, desc, "policy", body)

def terms():
    rel = ""
    blocks = [
        ("Who you are buying from", [f"Balance Clinic Spa Beauty, {ADDRESS}. Phone {TEL}, email {MAIL}. These terms cover treatments, courses and gift vouchers bought through this website."]),
        ("Ordering and payment", ["Prices are in euro and include VAT where it applies. Payment is taken securely by Stripe when you place your order. We never see or store your card details.",
                                  "Once you have paid you will receive a receipt by email, and we will phone you within one working day to arrange your appointment."]),
        ("Consultation and suitability", ["Every treatment starts with a consultation, and laser hair removal starts with a patch test. If your therapist finds that a treatment is not suitable for you, we will offer an alternative or refund what you paid for it in full.",
                                          "Some treatments, including injectables, cannot be bought online because they need a consultation first."]),
        ("Changing or cancelling an appointment", ["Please give us at least 24 hours' notice if you need to move or cancel an appointment, so we can offer the time to someone else. Appointments missed without notice may be counted as taken."]),
        ("Refunds", ["You can cancel an online order within 14 days of buying it and receive a full refund, as long as the treatment has not been carried out. If you have started a course, the sessions you have already had are charged at the single-session price and the balance is refunded.",
                     f"Refunds are made to the card you paid with, normally within 5 to 10 working days. To ask for one, call us, email {EMAIL} or use the contact page and quote your order number."]),
        ("Courses", ["Courses of 3, 6 or 10 sessions are for one person and one treatment area. Sessions are spaced as your therapist recommends, and a course should be used within 18 months of purchase."]),
        ("Gift vouchers", ["Gift vouchers are valid for five years from the date of purchase and can be used against any treatment. They cannot be exchanged for cash. Please treat a voucher like cash: we cannot replace one that is lost.",
                           "Vouchers bought in a sale, such as Black Friday, are sold at the offer price while the offer runs and carry their full face value."]),
        ("Results", ["Everybody responds differently to treatment, so results vary from person to person and cannot be guaranteed. Your therapist will tell you honestly what to expect at your consultation."]),
        ("Questions", [f"Call {TEL}, email {MAIL} or send a message from the <a href=\"{rel}contact.html\">contact page</a>. Nothing in these terms affects your rights as a consumer under Irish and EU law."]),
    ]
    return policy(rel, "Terms &amp; <em>refunds.</em>", "How ordering, appointments, cancellations and refunds work when you buy online.", "Terms", "Terms of sale",
                  blocks, "Terms & Refunds | Balance Clinic Navan", "Terms of sale, cancellation and refund policy for Balance Clinic Spa Beauty, Navan.")

def privacy():
    rel = ""
    blocks = [
        ("Who is responsible for your data", [f"Balance Clinic Spa Beauty, {ADDRESS}, is the data controller for information collected through this website. Phone {TEL}, email {MAIL}."]),
        ("What we collect", ["When you send a booking request or message: your name, phone number, email address and what you tell us about the treatment you want.",
                             "When you pay online: your name, email address, phone number, billing details and what you bought. Card details go directly to Stripe, our payment provider. We never see or store them.",
                             "Your basket is saved in your own browser so it is still there when you come back. It is not sent to us until you order."]),
        ("How we use it", ["To arrange and carry out your appointment, take payment, send your receipt, and answer your questions. We do not sell your information or use it for advertising."]),
        ("Who else handles it", ["Stripe processes payments. Web3Forms delivers messages from our forms to the clinic. The site is hosted by Vercel, and fonts are loaded from Google Fonts. Each of these receives only what it needs to do that job."]),
        ("Health information", ["Anything about your health that you share at a consultation is recorded in the clinic, kept confidential and used only to treat you safely. Please do not send medical details through the website forms."]),
        ("How long we keep it", ["Payment records are kept for six years, as tax law requires. Messages and booking requests are kept only for as long as we need them to look after you."]),
        ("Cookies", ["This site does not use advertising or tracking cookies. Stripe sets cookies on its own payment page to keep payments secure and prevent fraud."]),
        ("Your rights", [f"You can ask to see, correct or delete the information we hold about you, or object to how we use it. Call {TEL}, email {MAIL} or use the <a href=\"{rel}contact.html\">contact page</a>. You also have the right to complain to the Data Protection Commission at dataprotection.ie."]),
    ]
    return policy(rel, "Privacy <em>notice.</em>", "What we collect when you book or pay, why, and the choices you have.", "Privacy", "Your data",
                  blocks, "Privacy | Balance Clinic Navan", "Privacy notice for Balance Clinic Spa Beauty, Navan.")

def not_found():
    """Shown for an address that does not exist (and cannot be matched to a page by api/lost.js)."""
    rel = "/"
    opts = [("Treatments", f'href="{rel}treatments/index.html"', "Skin, body and beauty treatments, each explained."),
            ("Laser hair removal", f'href="{rel}laser/index.html"', "For women and men, with prices by area."),
            ("Price list", f'href="{rel}price-list.html"', "Every treatment and price, with search."),
            ("Gift vouchers", f'href="{rel}shop/gift-vouchers.html"', "Choose an amount and buy online."),
            ("Book online", BOOK, "See live availability and book your appointment."),
            ("Contact", f'href="{rel}contact.html"', f"Call {PHONE} or find us on Trimgate Street.")]
    cards = "".join(f'<a class="opt" {h} data-reveal><h3>{t}</h3><p>{d}</p><span class="link">Open {ARROW}</span></a>' for t, h, d in opts)
    body = phero(rel, [("Home", "index.html")], "This page has <em>moved.</em>", "We have a new website, so the page you were looking for has a new address. Everything is still here.", word="Moved",
                 ctas=f'<a class="btn btn-lime" href="{rel}index.html">Go to the home page {ARROW}</a><a class="btn btn-ghost-light" href="tel:{PHONE_INTL}">Call {PHONE}</a>')
    body += f'<section class="sec" style="padding-top:clamp(50px,6vw,80px)"><div class="book-opts nf">{cards}</div></section>'
    return page(rel, "Page Not Found | Balance Clinic Navan", "This page has moved. Find treatments, prices and booking for Balance Clinic Spa Beauty, Navan.", "none", body)

def sitemap():
    import datetime
    today = datetime.date.today().isoformat()
    rows = "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in sorted(set(INDEXED), key=lambda u: (u.count("/"), u)))
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'

ROBOTS = f"""User-agent: *
Allow: /
Disallow: /admin
Disallow: /api/
Disallow: /basket
Disallow: /thank-you

Sitemap: {SITE}/sitemap.xml
"""

def site_data():
    """For api/lost.js: the pages that exist, and the not-found page it serves when an old address has no match."""
    import json
    paths = sorted(u[len(SITE):] or "/" for u in set(INDEXED))
    return json.dumps({"paths": paths, "treatments": [t["slug"] for t in T if t["slug"] != "laser-hair-removal"], "posts": [p["slug"] for p in POSTS],
                       "notFound": finalize("404.html", not_found())}, ensure_ascii=False) + "\n"

def book():
    rel = "../"
    body = phero(rel, [("Home", "index.html")], "Book a <em>treatment.</em>", "Pick your treatment and a time that suits in our online booking. Or send us a request and we will find the slot for you.", word="Book",
                 ctas=f'<a class="btn btn-lime" {BOOK}>Book online now {ARROW}</a><a class="btn btn-ghost-light" href="tel:{PHONE_INTL}">Call {PHONE}</a>')
    body += f'''<section class="sec" style="padding-top:clamp(50px,6vw,80px)">
  <div class="book-opts">
    <a class="opt on" {BOOK} data-reveal><span class="k">Option 01 · Instant</span><h3>Book online</h3><p>See live availability and confirm your appointment in a couple of minutes. Opens our booking page.</p><span class="link">Book now {ARROW}</span></a>
    <a class="opt" href="{rel}book/online-consultation.html" data-reveal><span class="k">Option 02</span><h3>Book an online consultation</h3><p>Not sure where to start? A short video call with a therapist to plan your treatment.</p></a>
  </div>
  <div class="split" style="align-items:start"><div><p class="eyebrow">Or send a request</p><h2 data-split style="margin:10px 0 26px">We'll call you back.</h2>{form(rel, "book")}</div>
  <aside class="aside"><div class="box" data-reveal><h3>Prefer to talk?</h3><p>Call the clinic on {TEL}. {HOURS_SHORT}.</p><button class="btn btn-lime copy" type="button" data-copy="046 906 0333" style="margin:0">Copy number</button></div><div class="facts" data-reveal><div><span>Address</span><span>8 Trimgate St, Navan</span></div><div><span>Hours</span><span>Tue to Sun, closed Mon</span></div><div><span>Consult</span><span>Included with every course</span></div><div><span>Vouchers</span><span>Accepted on all treatments</span></div></div></aside></div>
</section>{visit(rel)}'''
    return page(rel, "Book a Treatment | Balance Clinic Navan", "Book laser, skin, body and beauty treatments online at Balance Clinic Spa Beauty, 8 Trimgate Street, Navan, Co. Meath.", "book", body)

def consultation():
    rel = "../"
    body = phero(rel, [("Home", "index.html"), ("Book", "book/index.html")], "Online <em>consultation.</em>", "A short video call with a therapist to look at your skin, answer questions and plan the right treatment before you visit.", word="Consult")
    body += f'''<section class="sec" style="padding-top:clamp(50px,6vw,80px)"><div class="split" style="align-items:start">
  <div><p class="eyebrow">How it works</p><h2 data-split>Fifteen minutes, properly spent.</h2>
    <div class="steps" data-reveal style="margin-top:28px"><div><div><b>Request a time</b>Use the form and tell us what you would like to discuss.</div></div><div><div><b>We send a link</b>You will get a video-call link for the agreed time.</div></div><div><div><b>Plan together</b>A therapist recommends a treatment or a course, with prices.</div></div></div>
    <div style="margin-top:36px">{form(rel, "consult")}</div></div>
  <aside class="aside"><div class="box" data-reveal><h3>Good for</h3><p>Skin concerns, laser suitability, body contouring plans, or simply choosing between two treatments.</p><a class="btn btn-lime" href="{rel}treatments/index.html">Browse treatments {ARROW}</a></div><div class="facts" data-reveal><div><span>Length</span><span>About 15 min</span></div><div><span>Format</span><span>Video call</span></div><div><span>Cost</span><span>Ask when booking</span></div></div></aside>
</div></section>{visit(rel)}'''
    return page(rel, "Online Consultation | Balance Clinic Navan", "Book an online skin or laser consultation with Balance Clinic Spa Beauty, Navan.", "book", body)

def contact():
    rel = ""
    body = phero(rel, [("Home", "index.html")], "Say <em>hello.</em>", "Questions, bookings, vouchers or directions. Call, message or drop in.", word="Hello")
    body += f'''<section class="sec" style="padding-top:clamp(50px,6vw,80px)"><div class="split" style="align-items:start">
  <div>{form(rel, "contact")}</div>
  <div class="details" data-reveal style="color:var(--ink)">
    <div style="border-color:var(--line)"><span style="color:var(--moss)">Address</span><div><strong>8 Trimgate Street, Townparks</strong><small style="color:var(--ink-2)">Navan, Co. Meath, C15 DHE9</small></div></div>
    <div style="border-color:var(--line)"><span style="color:var(--moss)">Phone</span><div><strong>{TEL}</strong><button class="copy" type="button" data-copy="046 906 0333" style="color:var(--moss);border-color:var(--line)">Copy</button><small style="color:var(--ink-2)">Call, or book online any time</small></div></div>
    <div style="border-color:var(--line)"><span style="color:var(--moss)">Email</span><div><strong class="em">{MAIL}</strong><small style="color:var(--ink-2)">For bookings and questions</small></div></div>
    <div style="border-color:var(--line)"><span style="color:var(--moss)">Hours</span><div>{hours_list("hrs ink")}<small style="color:var(--ink-2)">Closed Mondays. Late evenings Thursday and Friday</small></div></div>
    <div style="border-color:var(--line)"><span style="color:var(--moss)">Follow</span><div>{social("social ink")}<small style="color:var(--ink-2)">Results, offers and behind the scenes</small></div></div>
    <div style="border-color:var(--line)"><span style="color:var(--moss)">Find us</span><div><strong><a href="{MAPS}" target="_blank" rel="noopener" style="border-color:var(--line)">Open in Google Maps</a></strong><small style="color:var(--ink-2)">Town centre, minutes from parking</small></div></div>
  </div>
</div></section>'''
    return page(rel, "Contact | Balance Clinic, 8 Trimgate Street, Navan", f"Call {PHONE} or email {EMAIL}. Balance Clinic Spa Beauty, 8 Trimgate Street, Navan, Co. Meath, C15 DHE9.", "contact", body)

def blog_index():
    rel = "../"
    cards = "".join(f'''<a class="post" href="{rel}blog/{p["slug"]}.html" data-reveal><div class="pic"><img src="{rel}assets/img/{p["img"]}" alt="" loading="lazy">{'<span class="vid">Video</span>' if p.get("video") else ''}</div><div class="txt"><span class="meta">{p["date"]}</span><h3>{p["title"]}</h3><p>{p["summary"]}</p></div></a>''' for p in POSTS)
    body = phero(rel, [("Home", "index.html")], "The <em>journal.</em>", "Skin science, treatment explainers and what is new in the clinic.", word="Blog")
    body += f'<section class="sec"><div class="posts">{cards}</div></section>{visit(rel)}'
    return page(rel, "Skin & Beauty Blog | Balance Clinic Navan", "Skin and treatment advice from the therapists at Balance Clinic Spa Beauty, Navan.", "blog", body)

def post_page(p):
    rel = "../"
    media = ""
    if p.get("video"):
        v, po = p["video"]
        media = f'<div class="vidbox" data-video="{rel}assets/video/{v}" data-poster="{rel}assets/img/{po}" data-title="{html.escape(p["title"])}" role="button" tabindex="0" aria-label="Play video"><video muted loop playsinline preload="metadata" poster="{rel}assets/img/{po}" src="{rel}assets/video/{v}" data-reel></video><div class="ply"><span>{PLAY}</span></div></div>'
    if p.get("compare"):
        cap = dict((k, c) for k, c, _ in RESULTS)[p["compare"]]
        media += ba(rel, p["compare"], cap, 9)
    body = phero(rel, [("Home", "index.html"), ("Blog", "blog/index.html")], p["title"], p["summary"], img=p["img"])
    body += f'<section class="article"><div class="inner"><p class="eyebrow">{p["date"]}</p>{media}{"".join(p["body"])}</div></section>{visit(rel)}'
    return page(rel, f"{p['title']} | Balance Clinic Navan", p["summary"], "blog", body)

# ---------------------------------------------------------------- write
# ---------------------------------------------------------------- price list pages
PINFO = {
    "skin": dict(slug="skin-face", img="ph-peel.jpg",
                 intro="Facials, peels, IPL and microneedling from trained skin therapists. Every course starts with a skin consultation so the plan fits your skin.",
                 related=["alumier-md-peels", "dermalogica-treatments", "lumenis-stellar-m22-ipl", "microneedling", "microneedling-with-exosomes", "idenel-liquid-microneedling"]),
    "body": dict(slug="body-contouring", img="ph-contour.jpg",
                 intro="Venus Legacy radio frequency for skin tightening, cellulite and contouring. Pay per session, or save with a course of 6 or 10.",
                 related=["body-contouring", "what-is-cellulite"]),
    "injectables": dict(slug="injectables", img="pc-injectables.jpg",
                        intro="Anti-wrinkle injections, lip filler and skin boosters. Every injectable treatment starts with a medical consultation.",
                        related=[]),
    "beauty": dict(slug="beauty", img="ph-beauty.jpg",
                   intro="Lashes, brows, manicures and Margaret Dabbs pedicures, finished to a clinic standard.",
                   related=["lashes", "expert-brows-lashes", "nails-manicure", "pedicure"]),
    "waxing": dict(slug="waxing", img="ph-waxing.jpg",
                   intro="Hot wax for the face, underarms and bikini, strip wax for larger areas. Times shown are for each treatment.",
                   related=["waxing"]),
}
def pfrom(groups): return min(p for _, _, rows in groups for _, _, p in rows)
def pcount(groups): return sum(len(rows) for _, _, rows in groups)
BAG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1.2 11.2a2 2 0 0 1-2 1.8H8.2a2 2 0 0 1-2-1.8L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>'
ADD_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="pl" d="M12 5v14M5 12h14"/><path class="ck" d="M5 12.5l4.5 4.5L19 7.5"/></svg>'

# Black Friday: (voucher value, sale price). Set BLACK_FRIDAY = False and rebuild to take the offer down everywhere.
BLACK_FRIDAY = False   # Black Friday 2026 ended. Set True (and OFFERS_ON) next November: see BLACK-FRIDAY.md
# Black Friday treatment offers (Pauline's flyers). Shown on shop/offers.html and bought through the basket.
# Each offer: (id, flyer image, title, [ (button label, price in euro, was price or 0) ... ], note)
# Laser courses are 10 sessions: 10 x the per-session price, in whole euros.
OFFERS_ON = False   # (unused: the offers page follows OFFER_SEASON below)
OFFER_CALL = "All areas treated. Call the clinic on " + "{TEL}" + " for combinations and packages tailor-made for you."
OFFERS = [
    ("laser-full-face-10", "laser-face", "Laser hair removal: full face, 10 sessions", [("10 sessions", 399, 0)], "€39.99 per session for 10 sessions."),
    ("laser-back-shoulders-10", "laser-back", "Laser hair removal: full back & shoulders, 10 sessions", [("10 sessions", 599, 0)], "€59.95 per session for 10 sessions."),
    ("laser-lower-legs-bikini-underarms-10", "laser-lower-legs", "Laser hair removal: lower legs, any bikini & underarms, 10 sessions", [("10 sessions", 549, 0)], "€54.95 per session for 10 sessions."),
    ("laser-full-legs-bikini-underarms-10", "laser-full-legs", "Laser hair removal: full legs, any bikini & underarms, 10 sessions", [("10 sessions", 699, 0)], "€69.95 per session for 10 sessions."),
    ("ipl-face-5", "ipl-face-5", "Lumenis M22 IPL: face × 5", [("5 sessions", 499, 1060)], ""),
    ("christmas-glow-stack", "christmas-glow-stack", "Christmas glow stack: Lumenis M22 IPL & Alumier Radiant peel", [("", 155, 370)], ""),
    ("caci-booster-8", "caci-booster-8", "8 CACI booster facials", [("8 facials", 699, 0)], "Add 2 Venus face treatments or 2 Alumier peels at 30% off. CALL"),
    ("anti-ageing-programme", "anti-ageing-programme", "Total anti-ageing programme: 10 CACI booster facials & 8 Venus Legacy neck & jowls", [("", 1250, 2050)], ""),
    ("caci-alumier-christmas", "caci-alumier", "Christmas prep: CACI facial + Alumier peel", [("", 185, 0)], ""),
    ("venus-face-neck-8", "venus-face-neck-8", "Venus Legacy", [("Face × 8", 499, 0), ("Neck & jowls × 8", 420, 0)], "CALL"),
    ("venus-thighs-6", "venus-thighs-6", "Venus Legacy: thighs × 6", [("6 sessions", 480, 1320)], "CALL"),
    ("dermapen-blue-light-ems", "dermapen", "Dermapen microneedling with blue light & EMS", [("", 499, 960)], ""),
    ("idenel-glassifier", "idenel-glassifier", "The Glassifier: Idenel liquid microneedling", [("", 149, 239)], ""),
    ("alumier-peels-4", "alumier-peels-4", "Any 4 Alumier peels", [("4 peels", 289, 0)], ""),
    ("alumier-advanced-peels-4", "alumier-advanced-peels-4", "Any 4 advanced Alumier peels", [("4 advanced peels", 399, 0)], ""),
    ("lymphatic-medicube", "lymphatic-medicube", "Full body lymphatic drainage massage & Medicube custom facial", [("", 120, 180)], ""),
    ("back-neck-indian-head", "back-neck-indian-head", "Back, neck & shoulder massage + Indian head massage", [("", 59, 0)], ""),
    ("alumier-products", "alumier-products", "15% off Alumier products", [], 'Shop Alumier MD online through our clinic portal and get 15% off. <a class="of-shop" href="https://eu.alumiermd.com?code=661300D1" target="_blank" rel="noopener">Shop Alumier with 15% off →</a>'),
]

# Christmas 2026 offers (Pauline's December flyers). Same format as OFFERS; images in assets/img/offers/xmas/.
XMAS_OFFERS = [
    ("xmas-laser-full-leg-bikini-underarm", "xmas/laser-flash", "Laser hair removal flash sale: full leg, bikini & underarm", [("6 sessions", 450, 550), ("10 sessions", 599, 799.50)], ""),
    ("xmas-christmas-lift", "xmas/christmas-lift", "The Christmas Lift: CACI non-surgical facelift & Venus Legacy neck & jowls", [("", 169, 208)], ""),
    ("xmas-glow-up", "xmas/christmas-glow-up", "The Christmas Glow Up: microneedling & nano needling", [("", 195, 260)], ""),
    ("xmas-skin-prep", "xmas/skin-prep", "The Christmas Skin Prep: Balance custom facial with LED therapy", [("", 85, 100)], ""),
    ("xmas-party-prep", "xmas/party-prep", "Christmas Party Prep: spray tan, BIAB with French tip or polish & shellac toes", [("", 90, 110)], ""),
    ("xmas-winter-warmer", "xmas/winter-warmer", "The Winter Warmer: hot stone full body massage & Venus face", [("", 179, 205)], ""),
    ("xmas-fresh-face", "xmas/fresh-face", "The Fresh Face Package: Alumier peel & Indian head massage", [("", 145, 190)], ""),
    ("xmas-snatched", "xmas/snatched", "Snatched for Christmas: Venus Legacy stomach & arms, 6 pack", [("", 150, 222)], "CALL"),
    ("xmas-venus-neck-jowls", "xmas/venus-neck-jowls", "Venus Legacy skin tightening: neck & jowls pack, 30% off", [("", 529, 0)], "CALL"),
    ("xmas-ipl-decollete", "xmas/ipl-decollete", "Stellar M22 IPL: décolleté pack of 5, get the neck free", [("", 699, 0)], ""),
    ("xmas-lycon-advanced", "xmas/lycon-advanced-10", "10% off Lycon advanced waxing: Hollywood, Brazilian & Californian", [], "10% off when you book a Hollywood, Brazilian or Californian with Lycon advanced wax. BOOK"),
]

# Which set the offers page shows: None (no offers page), "blackfriday" or "christmas".
OFFER_SEASON = "christmas"
OFFER_SETS = {
    "blackfriday": dict(items=OFFERS, section="Black Friday offers", menu="Black Friday Offers", menu_tag="Up to 80% off", word="Offers",
        h1="Black Friday <em>offers.</em>", lead="80% off medical-grade laser hair removal in Navan, and our best Black Friday prices of the year on skin, body and spa treatments. Buy online now and we will call you to book.",
        eyebrow="Black Friday", h2="Our best offers <em>of the year.</em>", catalog="Black Friday offers Navan: 80% off medical-grade laser hair removal",
        seo_title="Black Friday Offers Navan | 80% Off Medical-Grade Laser Hair Removal | Balance Clinic",
        seo_desc="Black Friday offers in Navan: 80% off medical-grade laser hair removal, full face course €399. Plus 50% off Lumenis IPL, Venus Legacy and CACI. Buy online at Balance Clinic, Trimgate St."),
    "christmas": dict(items=XMAS_OFFERS, section="Christmas offers", menu="Christmas Offers", menu_tag="Gift ideas", word="Christmas",
        h1="Christmas <em>offers.</em>", lead="Laser hair removal flash sale, CACI and Venus Legacy lifts, glow-up facials and party prep. Treat yourself, or treat someone you love. Buy online now and we will call you to book.",
        eyebrow="Christmas at Balance", h2="Our Christmas <em>specials.</em>", catalog="Christmas offers Navan: laser hair removal flash sale, CACI, Venus Legacy and facials",
        seo_title="Christmas Offers Navan | Laser Hair Removal Flash Sale, CACI & Facials | Balance Clinic",
        seo_desc="Christmas offers at Balance Clinic Navan: laser hair removal full leg, bikini & underarm 6 sessions €450, CACI & Venus Christmas Lift €169, custom facial with LED €85. Gift vouchers too."),
}

# A time-limited voucher special: shown in the top bar and on the vouchers pages only between these times (UTC; Ireland is UTC in winter).
# The discount itself is set up in VoucherConnect; this only tells people about it.
VOUCHER_SPECIAL = dict(start="2026-12-11T00:00:00Z", end="2026-12-13T00:00:00Z", short="10% off gift vouchers", long="10% off all gift vouchers, this Friday & Saturday only", label="This weekend only")

VOUCHER_STORE = "https://balanceclinic.voucherconnect.com"   # VoucherConnect sells the vouchers and emails them to the buyer
VSTORE = f'href="{VOUCHER_STORE}" target="_blank" rel="noopener"'
BF_DEALS = ((50, 39), (100, 75), (200, 150), (500, 350))
def bf_off(): return max(round((v - p) / v * 100) for v, p in BF_DEALS)

OFFLINE_SECTIONS = {"Injectables"}   # need a consultation first, so they are not sold online
VOUCHERS = (25, 50, 75, 100, 150, 200)

def item_id(*parts):
    return re.sub(r"[^a-z0-9]+", "-", " ".join(p for p in parts if p).lower()).strip("-")

def prow(section, group, name, detail, price):
    """A price row. Rows with a price can be added to the basket."""
    def esc(x): return html.escape(x, quote=True)
    cell = f'<td>{esc(name)}{"<small>" + esc(detail) + "</small>" if detail else ""}</td>'
    if not price:
        return f'<tr>{cell}<td>On consultation</td></tr>'
    if section in OFFLINE_SECTIONS:
        return f'<tr>{cell}<td><span class="pp">€{price:,}</span><small class="pcons">Consultation first</small></td></tr>'
    data = f'data-item="{item_id(section, group, name, detail)}" data-name="{esc(name)}" data-group="{esc(group)}" data-section="{esc(section)}" data-detail="{esc(detail)}" data-price="{price}"'
    return (f'<tr {data}>{cell}<td><span class="pp">€{price:,}</span>'
            f'<button class="padd" type="button" aria-pressed="false" aria-label="Add {esc(name)} to basket">{ADD_SVG}</button></td></tr>')

def pgroups_html(groups, section=""):
    def esc(x): return html.escape(x, quote=False)
    gh = ""
    for g, note, rows in groups:
        trs = "".join(prow(section, g, name, d, price) for name, d, price in rows)
        gh += f'<div class="pgroup" data-reveal><h3>{esc(g)}</h3>{"<p class=gnote>" + esc(note) + "</p>" if note else ""}<table>{trs}</table></div>'
    return gh

def price_chips(rel, current):
    items = [("all", "All prices", "price-list.html")]
    items += [(sid, title, f"prices/{PINFO[sid]['slug']}.html") for sid, title, _ in PRICES]
    items += [("laser", "Laser hair removal", "laser/index.html")]
    return "".join(f'<a class="{"on" if k == current else ""}" href="{rel}{h}">{html.escape(t, quote=False)}</a>' for k, t, h in items)

def pcard(rel, sid, title, groups):
    i = PINFO[sid]
    return (f'<a class="hcard" href="{rel}prices/{i["slug"]}.html"><img src="{rel}assets/img/{i["img"]}" alt="" loading="lazy">'
            f'<span class="arrow"><svg viewBox="0 0 16 16"><path d="M2 8h11M9 4l4 4-4 4"/></svg></span>'
            f'<div><p class="lc-k">{pcount(groups)} treatments</p><h3>{html.escape(title, quote=False)}</h3><div class="tags"><span>From €{pfrom(groups)}</span></div></div></a>')

def price_cat_page(sid, title, groups):
    rel = "../"
    i = PINFO[sid]
    t_esc = html.escape(title, quote=False)
    chips = price_chips(rel, sid)
    related = "".join(tcard(rel, TMAP[x]) for x in i["related"])
    rel_html = f'<section class="sec" style="padding-top:0"><div class="psec" style="margin-bottom:0"><div class="psec-head"><h2 data-split>Treatments explained</h2><span>Learn more</span></div><div class="tlist">{related}</div></div></section>' if related else ""
    body = phero(rel, [("Home", "index.html"), ("Price List", "price-list.html")], f"{t_esc} <em>prices.</em>", i["intro"], img=i["img"],
                 ctas=f'<a class="btn btn-lime" {BOOK}>Book a treatment {ARROW}</a><a class="btn btn-ghost-light" href="{rel}price-list.html">All prices</a>')
    body += f'''<section class="sec price-sec">
  <div class="pbar"><nav class="pchips" aria-label="Price list sections">{chips}</nav>
    <label class="psearch"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input id="price-search" type="search" placeholder="Search {t_esc.lower()} treatments" aria-label="Search {t_esc.lower()} treatments" autocomplete="off"></label></div>
  <div class="psec"><div class="psec-head"><h2 data-split>{t_esc}</h2><span>{pcount(groups)} treatments · from €{pfrom(groups)}</span></div><div class="pgrid{" one" if len(groups) == 1 else ""}">{pgroups_html(groups, title)}</div></div>
  <p class="pempty" hidden>No {t_esc.lower()} treatments match that search. Try a shorter word, or see <a href="{rel}price-list.html">all prices</a>.</p>
  <div class="pnote">All prices are in euro and confirmed at booking. Call {TEL} for a quote on a course or a package.</div>
</section>
{rel_html}
{visit(rel)}'''
    return page(rel, f"{title} Prices in Navan | Balance Clinic", f"{title} prices at Balance Clinic Spa Beauty, Trimgate Street, Navan, Co. Meath. Book online or call {PHONE}.", "prices", body)

# ---------------------------------------------------------------- laser hair removal
CHEV = '<svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
CHEV_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'
# Each area: (name, detail, price in euro or None). Fill in prices when the clinic confirms them.
LASER_SESSIONS = (1, 3, 6, 10)
# Each area: (name, detail, (price for 1, 3, 6, 10 sessions) in euro). From the clinic's laser price list.
LASER = [
    ("women", "For Women", [
        dict(slug="bikini", name="Bikini", img="ph-la-bikini.jpg",
             intro="From a neat bikini line to a full Hollywood, laser keeps the bikini area smooth without the rash, ingrown hairs and regrowth that come with shaving and waxing.",
             rows=[("Any bikini", "Line, Brazilian or Hollywood", (73.95, 175, 290, 375)), ("Any bikini & underarms", "", (73.95, 175, 290, 375)),
                   ("Navel to pubic line", "", (38.95, 85.95, 149, 168))]),
        dict(slug="face", name="Face", img="ph-la-face.jpg",
             intro="Upper lip, chin and the sides of the face are the most popular areas for women. Small areas mean short sessions, often under ten minutes.",
             rows=[("Lip", "", (46.95, 115.95, 199, 219)), ("Chin", "", (46.95, 115.95, 199, 219)), ("Lip & chin", "", (57, 155, 259, 329.5)),
                   ("Jawline & chin", "", (55.95, 155, 259, 319)), ("Centre brows", "", (38.95, 85.95, 149, 155)), ("Sides of face", "", (57, 105, 259, 329.5)),
                   ("Front of neck", "", (57, 105, 259, 329.5)), ("Full face", "", (89.95, 260, 319, 425)), ("Full face & front of neck", "", (110, 285, 369, 455))]),
        dict(slug="upper-body", name="Upper Body", img="ph-la-upper.jpg",
             intro="Underarms are the most requested area of all. Arms, stomach and lower back are treated with the same handpiece, which cools the skin with every pulse.",
             rows=[("Underarms", "", (48.95, 118, 159, 210)), ("Nipples", "", (48.95, 118, 159, 210)), ("Forearms", "", (68.95, 185, 325, 485)),
                   ("Full arms", "", (99.95, 275, 420, 580)), ("Stomach", "", (99.95, 240, 390, 559)), ("Lower back", "", (68.95, 185, 328, 485))]),
        dict(slug="lower-body", name="Lower Body", img="ph-la-lower.jpg",
             intro="Legs are the largest area most clients treat. Lower legs take around 20 minutes and full legs about 40, and the smooth finish lasts between maintenance visits.",
             rows=[("Lower legs", "", (68.95, 185, 328, 488)), ("Full legs", "", (129.95, 269.95, 529, 699.5)), ("Buttocks", "", (79.95, 229, 369, 580))]),
        dict(slug="full-body", name="Full Body", img="ph-la-full.jpg",
             intro="Combine areas in one appointment and one course. Packages are the best value per area and save the most time over a year.",
             rows=[("Lower legs, any bikini & underarms", "Package", (120, 269, 478, 749.5)), ("Full legs, any bikini & underarms", "Package", (145, 299, 550, 799.5)),
                   ("Full body & full face", "", (249.95, 575, 895, 1350))]),
    ]),
    ("men", "For Men", [
        dict(slug="face", name="Face", img="ph-la-men.jpg",
             intro="Shape the beard line, clear the neck and stop shaving rash for good. Laser is ideal for ingrown hairs along the jaw and neck.",
             rows=[("Full beard", "", (79.95, 215, 365, 550)), ("Full beard & neck", "", (87.95, 230, 399, 529)), ("Front or back of neck", "", (57, 155, 255, 375)),
                   ("Centre brow", "", (31, 76, 125, 155)), ("Ears", "", (36, 99, 178, 216)), ("Nose", "", (58, 163, 274, 395))]),
        dict(slug="upper-body", name="Upper Body", img="ph-la-men.jpg",
             intro="Chest, stomach, back and shoulders are the areas men treat most. Large areas are covered quickly with a wide handpiece.",
             rows=[("Chest or stomach", "", (64.95, 179.85, 299.7, 495)), ("Chest & stomach", "", (73, 207, 349, 499)), ("Shoulders", "", (69.95, 195, 330, 499.5)),
                   ("Full back", "", (88, 230, 405, 640)), ("Full back & shoulders", "", (99.95, 268, 478, 699.95)), ("Lower back", "", (65, 168, 245, 365)),
                   ("Underarms", "", (58, 116, 208, 275)), ("Forearms", "", (89.95, 280, 370, 449.75)), ("Full arms", "", (108, 278, 399, 525))]),
        dict(slug="lower-body", name="Lower Body", img="ph-la-lower.jpg",
             intro="Smooth legs for sport, cycling or simply less upkeep. Lower legs or the full leg in one session.",
             rows=[("Lower legs", "", (125, 348, 599.95, 898.95)), ("Full legs", "", (133, 365, 635, 928))]),
        dict(slug="full-body", name="Full Body", img="ph-la-full.jpg",
             intro="One course for everything below the neck, and the best value per area.",
             rows=[("Full body", "Excluding face", (276, 749, 1350, 1795))]),
    ]),
]

def eur(p):
    """€73.95, €175, €1,350"""
    return f"€{p:,.2f}" if p != int(p) else f"€{int(p):,}"
def lfrom(area):
    ps = [r[2][0] for r in area["rows"] if r[2]]
    return eur(min(ps)) if ps else None

def laser_panels(rel):
    def pnl(pid, back_label, back_to, title, items):
        back = f'<button class="mback" type="button" data-back>{CHEV_L}{back_label}</button>'
        return f'<div class="mpanel" id="{pid}" aria-hidden="true">{back}<p class="mtitle">{title}</p>{items}<a class="btn btn-lime mcta" {BOOK}>Book a consultation</a></div>'
    top = (f'<a class="mlink" data-panel="mp-laser-women" href="{rel}laser/women/bikini.html">For Women{CHEV}</a>'
           f'<a class="mlink" data-panel="mp-laser-men" href="{rel}laser/men/face.html">For Men{CHEV}</a>'
           f'<a class="mlink" href="{rel}laser/index.html">Learn more</a><a class="mlink" href="{rel}laser/index.html#pricing">Pricing</a>')
    out = pnl("mp-laser", "Menu", "", "Laser Hair Removal", top)
    for gid, label, areas in LASER:
        items = "".join(f'<a class="mlink" href="{rel}laser/{gid}/{a["slug"]}.html">{a["name"]}</a>' for a in areas)
        items += f'<a class="mlink sm" href="{rel}laser/index.html#{gid}">Learn more</a><a class="mlink sm" href="{rel}laser/index.html#pricing">Pricing</a>'
        out += pnl(f"mp-laser-{gid}", "Laser Hair Removal", "mp-laser", label, items)
    items = f'<a class="mlink" href="{rel}price-list.html">All prices</a>'
    items += "".join(f'<a class="mlink" href="{rel}prices/{PINFO[sid]["slug"]}.html">{html.escape(title, quote=False)}</a>' for sid, title, _ in PRICES)
    items += f'<a class="mlink" href="{rel}laser/index.html">Laser hair removal</a>'
    out += pnl("mp-prices", "Menu", "", "Price List", items)
    return out

def lcard(rel, gid, a, label):
    f = lfrom(a)
    tag = f"From {f}" if f else "6 to 8 sessions"
    words = html.escape(" ".join([label, a["name"]] + [n + " " + d for n, d, _ in a["rows"]]).lower())
    return (f'<a class="hcard" data-search="{words}" href="{rel}laser/{gid}/{a["slug"]}.html"><img src="{rel}assets/img/{a["img"]}" alt="" loading="lazy">'
            f'<span class="arrow"><svg viewBox="0 0 16 16"><path d="M2 8h11M9 4l4 4-4 4"/></svg></span>'
            f'<div><p class="lc-k">{label}</p><h3>{a["name"]}</h3><div class="tags"><span>{tag}</span></div></div></a>')

def ltable(a, label=""):
    """Each area with its four course prices; every price can go in the basket."""
    def esc(x): return html.escape(x, quote=True)
    group = f'{a["name"]}{" · " + label.replace("For ", "").lower() if label else ""}'
    out = ""
    for n, d, prices in a["rows"]:
        opts = ""
        for k, p in zip(LASER_SESSIONS, prices):
            sess = f'{k} session{"s" if k > 1 else ""}'
            data = (f'data-item="{item_id("laser", group, n, sess)}" data-name="{esc(n)}" data-group="{esc(group)}" '
                    f'data-section="Laser hair removal" data-detail="{sess}" data-price="{p}"')
            opts += f'<button class="lopt" type="button" {data} aria-pressed="false" aria-label="Add {esc(n)}, {sess}, {eur(p)} to basket"><span>{sess}</span><b>{eur(p)}</b></button>'
        out += f'<div class="lrow"><div class="ln">{esc(n)}{"<small>" + esc(d) + "</small>" if d else ""}</div><div class="lopts">{opts}</div></div>'
    head = '<div class="lhead"><span></span><div class="lopts">' + "".join(f'<span>{k} session{"s" if k > 1 else ""}</span>' for k in LASER_SESSIONS) + '</div></div>'
    return f'<div class="lrows">{head}{out}</div>'

def laser_steps_faq(rel):
    t = TMAP["laser-hair-removal"]
    steps = "".join(f'<div class="lstep" data-reveal><b>0{i+1}</b><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(t["steps"]))
    facts = "".join(f'<div><span>{a}</span><span>{b}</span></div>' for a, b in t["facts"])
    faqs = "".join(f'<details><summary>{q}<i></i></summary><div class="a">{a}</div></details>' for q, a in t["faqs"])
    return f'''<section class="sec sage"><div class="sec-head"><div><p class="eyebrow">How it works</p><h2 data-split>Smooth in three steps.</h2></div><div class="facts lfacts" data-reveal>{facts}</div></div><div class="lsteps">{steps}</div></section>
<section class="sec"><div class="faq"><h2 data-split>Questions, answered.</h2><div data-reveal>{faqs}</div></div></section>'''

def laser_hub():
    rel = "../"
    t = TMAP["laser-hair-removal"]
    tabs = "".join(f'<button type="button" class="ltab{" on" if i == 0 else ""}" data-tab="{gid}" role="tab" aria-selected="{"true" if i == 0 else "false"}">{label}</button>' for i, (gid, label, _) in enumerate(LASER))
    panels = "".join(f'<div class="lgrid" id="{gid}" data-tabpanel="{gid}" role="tabpanel"{"" if i == 0 else " hidden"}>' + "".join(lcard(rel, gid, a, label) for a in areas) + '</div>' for i, (gid, label, areas) in enumerate(LASER))
    prose = "".join(f"<p>{x}</p>" for x in t["body"])
    benefits = "".join(f"<li>{b}</li>" for b in t["benefits"])
    pricing = ""
    for gid, label, areas in LASER:
        groups = "".join(f'<div class="pgroup" data-reveal><h3><a href="{rel}laser/{gid}/{a["slug"]}.html">{a["name"]}</a></h3>{ltable(a, label)}</div>' for a in areas)
        pricing += f'<div class="psec"><div class="psec-head"><h2 data-split>{label}</h2><span>{sum(len(a["rows"]) for a in areas)} areas</span></div><div class="pgrid">{groups}</div></div>'
    body = phero(rel, [("Home", "index.html"), ("Treatments", "treatments/index.html")], "Laser hair <em>removal.</em>", t["intro"], img="ph-la-full.jpg",
                 ctas=f'<a class="btn btn-lime" {BOOK}>Book a consultation {ARROW}</a><a class="btn btn-ghost-light" href="#pricing">See prices</a>')
    search = '<label class="psearch"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input id="price-search" type="search" placeholder="Search laser areas" aria-label="Search laser areas" autocomplete="off"></label>'
    body += f'''<section class="sec price-sec lhub"><div class="pbar"><nav class="pchips" aria-label="Price list sections">{price_chips(rel, "laser")}</nav>{search}</div>
  <div class="sec-head"><div><p class="eyebrow">Choose an area</p><h2 data-split>Where would you like to be smooth?</h2></div>
  <div class="ltabs" role="tablist" data-tabs>{tabs}</div></div>{panels}
  <p class="pempty" hidden>No laser areas match that search. Try a shorter word, or see <a href="{rel}price-list.html">all prices</a>.</p></section>
<section class="tbody"><div class="inner"><div class="prose"><h2 data-split>About laser hair removal</h2>{prose}<h2 data-split>Good for</h2><ul data-reveal>{benefits}</ul></div>
  <aside class="aside"><div class="box" data-reveal><h3>Start with a patch test</h3><p>Every course begins with a consultation and patch test, so the settings suit your skin and hair. Call {TEL} or book online.</p><a class="btn btn-lime" {BOOK}>Book a consultation {ARROW}</a></div></aside></div></section>
{laser_steps_faq(rel)}
<section class="sec price-sec" id="pricing"><div class="sec-head"><div><p class="eyebrow">Pricing</p><h2 data-split>Laser prices by area.</h2></div><p data-reveal>Book a single session, or save with a course of 3, 6 or 10. Tap a price to add it to your basket.</p></div>{pricing}</section>
{visit(rel)}'''
    return page(rel, "Laser Hair Removal Navan | Women & Men | Balance Clinic", "Medical-grade laser hair removal for women and men in Navan, Co. Meath. Single sessions or courses of 3, 6 or 10 at Balance Clinic Spa Beauty.", "laser", body)

def laser_area(gid, label, areas, a):
    rel = "../../"
    genders = ""
    for g2, l2, ar2 in LASER:
        target = next((x for x in ar2 if x["slug"] == a["slug"]), ar2[0])
        genders += f'<a class="{"on" if g2 == gid else ""}" href="{rel}laser/{g2}/{target["slug"]}.html">{l2}</a>'
    chips = "".join(f'<a class="{"on" if x["slug"] == a["slug"] else ""}" href="{rel}laser/{gid}/{x["slug"]}.html">{x["name"]}</a>' for x in areas)
    f = lfrom(a)
    badge = f'<div class="lbadge"><small>From</small><b>{f}</b></div>' if f else '<div class="lbadge"><small>Course of</small><b>6–8</b><small>sessions</small></div>'
    others = "".join(lcard(rel, gid, x, label) for x in areas if x["slug"] != a["slug"])
    body = phero(rel, [("Home", "index.html"), ("Laser", "laser/index.html"), (label, f"laser/index.html#{gid}")], f'Laser hair removal <em>{label.lower()}</em>', a["intro"], img=a["img"],
                 ctas=f'<a class="btn btn-lime" {BOOK}>Book a consultation {ARROW}</a><a class="btn btn-ghost-light" href="#prices">{a["name"]} prices</a>')
    body += f'''<section class="sec lsec">
  <div class="pbar lbar"><nav class="lgender" aria-label="Women or men">{genders}</nav><nav class="pchips" aria-label="Areas">{chips}</nav></div>
  <div class="larea">
    <div class="lpic reveal-img"><img src="{rel}assets/img/{a["img"]}" alt="Laser hair removal, {a["name"].lower()}">{badge}</div>
    <div class="ltext" id="prices"><p class="eyebrow">{label}</p><h2 data-split>{a["name"]}</h2><p class="lead" data-reveal>{a["intro"]}</p>
      <div class="pgroup" data-reveal><h3>Areas &amp; prices</h3>{ltable(a, label)}</div>
      <p class="gnote" data-reveal>Choose a single session or save with a course of 3, 6 or 10. Most clients need 6 to 8 sessions, 4 to 8 weeks apart.</p>
      <div class="ctas" data-reveal><a class="btn btn-moss" {BOOK}>Book a consultation {ARROW}</a><a class="btn btn-ghost" href="{rel}laser/index.html#pricing">All laser prices</a></div></div>
  </div>
</section>
{laser_steps_faq(rel)}
<section class="sec"><div class="sec-head"><div><p class="eyebrow">{label}</p><h2 data-split>Other areas.</h2></div></div><div class="lgrid">{others}</div></section>
{visit(rel)}'''
    return page(rel, f"Laser Hair Removal {label} in Navan: {a['name']} | Balance Clinic", f"{a['name']} laser hair removal {label.lower()} in Navan, Co. Meath, from {lfrom(a)} a session. Balance Clinic Spa Beauty, Trimgate Street.", "laser", body)


def catalog():
    """id -> name, price in cent, description. api/checkout.js prices every basket line from this."""
    import json
    out = {}
    def add(iid, name, cents, desc, send=False, value=None):
        assert iid not in out, f"duplicate basket id: {iid}"
        out[iid] = {"n": name, "p": cents, "d": desc}
        if send: out[iid]["s"] = 1     # something the clinic posts or emails, so the order shows as "to send"
        if value: out[iid]["v"] = value  # a gift voucher: its face value in euro, printed on the voucher the buyer receives
    for sid, title, groups in PRICES:
        if title in OFFLINE_SECTIONS: continue
        for g, _, rows in groups:
            for name, d, price in rows:
                if not price: continue
                # the name is what the clinic and the receipt show, so it has to stand on its own: "Venus Legacy: Face", "Leg vein removal (30 min)"
                full = name if g.lower() in name.lower() or name.lower() in g.lower() else f"{g}: {name}"
                short = bool(re.fullmatch(r"\d+ (min|sessions?)|Single session", d))
                if short: full += f" ({d})"
                add(item_id(title, g, name, d), full, round(price * 100), " · ".join(x for x in (title, "" if short else d) if x))
    for gid, label, areas in LASER:
        for a in areas:
            group = f'{a["name"]} · {label.replace("For ", "").lower()}'
            for n, d, prices in a["rows"]:
                for k, p in zip(LASER_SESSIONS, prices):
                    sess = f'{k} session{"s" if k > 1 else ""}'
                    who = label.replace("For ", "").lower()
                    add(item_id("laser", group, n, sess), f"Laser: {n} ({who}, {sess})", round(p * 100), f"Laser hair removal · {a['name']}")
    if OFFER_SEASON:   # the season's treatment offers
        for oid, img, title, opts, note in OFFER_SETS[OFFER_SEASON]["items"]:
            for label, price, was in opts:
                add(f"offer-{oid}" + (f"-{item_id(label)}" if len(opts) > 1 else ""), f"{title} ({label.lower()})" if len(opts) > 1 else title, round(price * 100), OFFER_SETS[OFFER_SEASON]["section"][:-1] + (f" · was {eur_amt(was)}" if was else ""))
    for v in ():   # gift vouchers are sold on VoucherConnect (VOUCHER_STORE), not through the basket
        add(f"gift-voucher-{v}", f"Gift voucher €{v}", v * 100, "Balance Clinic gift voucher", send=True, value=v)
    if False:   # Black Friday vouchers are sold on VoucherConnect too
        for v, p in BF_DEALS:
            add(f"bf-voucher-{v}", f"Black Friday gift voucher, €{v} value", p * 100, f"Black Friday offer: €{v} voucher for €{p}", send=True, value=v)
    return json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True) + "\n"

VERCEL = """{
  "cleanUrls": true,
  "trailingSlash": false,
  "redirects": [
    { "source": "/treatments/laser-hair-removal", "destination": "/laser", "permanent": true },
    { "source": "/prices/laser-hair-removal", "destination": "/laser", "permanent": true }
  ],
  "rewrites": [
    { "source": "/((?!api/|assets/).*)", "destination": "/api/lost?p=$1" }
  ],
  "headers": [
    {
      "source": "/admin(.*)",
      "headers": [
        { "key": "X-Robots-Tag", "value": "noindex, nofollow" },
        { "key": "X-Frame-Options", "value": "DENY" },
        { "key": "Cache-Control", "value": "no-store" }
      ]
    }
  ]
}
"""

NOINDEX = {"basket.html", "thank-you.html", "voucher.html", "404.html"}
INDEXED = []                                   # canonical URLs, for the sitemap
def clean_url(path):
    p = re.sub(r"(^|/)index\.html$", r"\1", path); p = re.sub(r"\.html$", "", p)
    return SITE + "/" + p.rstrip("/")
def finalize(path, content):
    if "%%SEO%%" in content:
        if path in NOINDEX: tags = '<meta name="robots" content="noindex,follow">'
        else:
            url = clean_url(path).rstrip("/") + ("/" if path == "index.html" else ""); INDEXED.append(url)
            tags = f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">'
        content = content.replace("%%SEO%%", tags)
    return content
def write(path, content):
    content = finalize(path, content)
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(content)

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1C3A2A"/><path d="M32 16v32M16 32h32" stroke="#8DC34B" stroke-width="4" stroke-linecap="round"/></svg>'

if __name__ == "__main__":
    write("assets/img/favicon.svg", FAVICON)
    write("index.html", home())
    write("treatments/index.html", treatments_index())
    for t in T:
        if t["slug"] != "laser-hair-removal": write(f"treatments/{t['slug']}.html", treatment_page(t))     # that one lives at /laser (redirected in vercel.json)
    write("laser/index.html", laser_hub())
    for gid, label, areas in LASER:
        for a in areas: write(f"laser/{gid}/{a['slug']}.html", laser_area(gid, label, areas, a))
    write("results/index.html", results())
    write("about/index.html", about()); write("about/team.html", team())
    write("price-list.html", price_list())
    write("basket.html", basket_page()); write("thank-you.html", thank_you()); write("voucher.html", voucher_page())
    write("terms.html", terms()); write("privacy.html", privacy())
    write("api/_catalog.json", catalog())
    for sid, title, groups in PRICES: write(f"prices/{PINFO[sid]['slug']}.html", price_cat_page(sid, title, groups))
    write("shop/index.html", shop()); (write("shop/offers.html", offers_page()) if OFFER_SEASON else None); write("shop/gift-vouchers.html", gift_vouchers()); write("shop/january-sale.html", january_sale())
    write("book/index.html", book()); write("book/online-consultation.html", consultation())
    write("contact.html", contact())
    write("blog/index.html", blog_index())
    for p in POSTS: write(f"blog/{p['slug']}.html", post_page(p))
    write("404.html", not_found())
    write("sitemap.xml", sitemap()); write("robots.txt", ROBOTS)
    write("api/_site.json", site_data())
    write("vercel.json", VERCEL)
    n = sum(1 for d, _, fs in os.walk(ROOT) if ".git" not in d for f in fs if f.endswith(".html"))
    print("built", n, "pages")
