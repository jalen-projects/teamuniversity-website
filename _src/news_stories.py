"""
NEWS STORIES — one page each
============================
A story that is longer than a notice gets its own page, linked from the top of
news.html and from the home page. Same shell as every other page; the story
sets its own link-preview card (img/og-*.jpg, made by build_share.py --news).

THE FACTS IN THESE STORIES COME FROM THE PRESS COVERAGE CREDITED AT THE FOOT OF
EACH ONE, checked against the university's own records (about.html for the
names of office holders). Nothing is added: no quote, figure or name that the
source does not carry. Gallery captions describe only what the photograph
shows; people are named only where the photographer named the file.

  * 17th Graduation, 27 November 2026 — New Vision, 29 November 2026
    (Erinah Nabasa). Venue name checked against the hotel's listings:
    Pope Paul VI Memorial Hotel, Ndeeba (Rubaga Division).
  * UHPAB assessment centre — The Informer, 8 December 2026
    (Patson Baraire Mushaija).
"""

import json
from urllib.parse import quote

from build import SITE, banner, sidenav, related, page_body
import media

G17 = "news-17th-graduation.html"
UHPAB = "news-uhpab-assessment-centre.html"


def side(current):
    return sidenav("News", [
        ("news.html", "All news", False),
        (G17, "The 17th Graduation", current == G17),
        (UHPAB, "UHPAB assessment centre", current == UHPAB),
        ("admissions.html", "Admissions notices", False),
        ("academics.html", "Academic calendar", False),
    ])


def share(page, title):
    url = f"{SITE}/{page}"
    text = quote(f"{title} {url}")
    return f"""<div class="share">
  <span>Share this story</span>
  <a href="https://wa.me/?text={text}" rel="noopener"><svg><use href="#i-whatsapp"/></svg>WhatsApp</a>
  <a href="https://www.facebook.com/sharer/sharer.php?u={quote(url, safe='')}" rel="noopener"><svg><use href="#i-facebook"/></svg>Facebook</a>
  <a href="https://twitter.com/intent/tweet?text={quote(title)}&amp;url={quote(url, safe='')}" rel="noopener"><svg><use href="#i-x"/></svg>X</a>
</div>"""


def jsonld(page, headline, description, image, date):
    data = {
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "headline": headline,
        "description": description,
        "image": [f"{SITE}/{image}"],
        "datePublished": date,
        "mainEntityOfPage": f"{SITE}/{page}",
        "author": {"@type": "Organization", "name": "Team University"},
        "publisher": {"@type": "Organization", "name": "Team University",
                      "logo": {"@type": "ImageObject", "url": f"{SITE}/img/crest-320.png"}},
    }
    return ('<script type="application/ld+json">\n'
            + json.dumps(data, indent=2, ensure_ascii=False) + "\n</script>\n")


# ------------------------------------------------------ 17th GRADUATION --
G17_HEADLINE = "More than 2,000 graduates receive their awards at Team University&rsquo;s 17th Graduation"
G17_PLAIN = "More than 2,000 graduates receive their awards at Team University's 17th Graduation"
G17_STANDFIRST = ("In Ndeeba on Friday 27 November 2026, the chief guest told the graduates "
                  "that a certificate is a passport to opportunities, not the final destination "
                  "&mdash; and challenged universities to turn research into things people can use.")
G17_DESCRIPTION = ("Team University's 17th Graduation, 27 November 2026: more than 2,000 graduates "
                   "received master's degrees, bachelor's degrees, diplomas and certificates.")

# (stem, caption) — the caption is also the alt text, so it says what is in the
# picture and no more.
G17_GALLERY = [
    ("grad17-procession", "The academic procession makes its way along the red carpet, with the band playing alongside."),
    ("grad17-high-table", "The high table, with the university mace, under the 17th Graduation banner."),
    ("grad17-chancellor", "Prof. Tarsis Bazana Kabwegyere, Chancellor of Team University."),
    ("grad17-registrar", "Dr E. James Ssegawa, Academic Registrar."),
    ("grad17-academics", "Senior academic staff stand in their gowns."),
    ("grad17-address", "An address is read from the high table."),
    ("grad17-stage", "Guests and university officials gather at the lectern."),
    ("grad17-lectern", "A speaker at the lectern."),
    ("grad17-seated", "Academic staff in their gowns, seated among the guests."),
    ("grad17-speaker", "A religious sister addresses the gathering."),
    ("grad17-clergy", "A member of the clergy among the guests."),
    ("grad17-graduate", "A graduate in cap and gown on the grounds."),
]


def gallery(items):
    tiles = []
    for stem, caption in items:
        big = media.widths(stem)[-1]
        tiles.append(
            f'<figure><a href="img/{stem}-{big}.jpg" data-caption="{caption}">'
            f'{media.picture(stem, caption, sizes="(max-width: 640px) 50vw, 280px")}</a>'
            f'<figcaption>{caption}</figcaption></figure>')
    return '<div class="photo-grid">\n  ' + "\n  ".join(tiles) + "\n</div>"


G17_BODY = f"""<p class="news-date">Graduation &middot; <time datetime="2026-11-27">27 November 2026</time></p>

<p class="lede">Team University held its 17th Graduation Ceremony on Friday 27 November 2026
at the Pope Paul VI Memorial Hotel, Ndeeba, in Rubaga Division, Kampala. More than 2,000
graduates received master&rsquo;s degrees, bachelor&rsquo;s degrees, diplomas and certificates.</p>

<figure class="lead-figure">
  {media.picture("grad17-procession", "The academic procession on the red carpet at the 17th Graduation, with the band playing alongside", sizes="(max-width: 960px) 100vw, 860px")}
  <figcaption>The academic procession opens the 17th Graduation Ceremony.</figcaption>
</figure>

<p>The Chancellor, Prof. Tarsis Bazana Kabwegyere, presided. The chief guest was
Mr Herbert Kawawa Mbabazi, Senior Presidential Advisor on Audit and Accountability, who
brought the greetings of President Yoweri Museveni to the graduates, their families and
the university.</p>

<h2>A passport, not a destination</h2>
<p>A certificate, the chief guest told the graduates, is a passport to opportunities, not
the final destination. They will be judged by their competence, and by their ability to
apply what they know.</p>

<blockquote class="pull">
  <p>&ldquo;Competence tells us what a graduate can do. Research tells us what is not yet
  known. Innovation is what happens when the two meet and something useful enters the
  world.&rdquo;</p>
  <cite>Mr Herbert Kawawa Mbabazi, chief guest</cite>
</blockquote>

<p>He challenged universities to strengthen research and innovation: to develop solutions
locally rather than copy technologies made elsewhere, and to carry out research that ends
in practical products, services and policies. He called on government, universities and
the private sector to invest more in research, and for the money spent on it to be
accounted for. Research, he said, is an investment, and it should benefit the taxpayers
and the communities who pay for it.</p>

<h2>Purpose beyond money</h2>
<p>The Vice Chancellor, Prof. A. J. Lutalo-Bosa, spoke to the graduates about freedom,
responsibility and the consequences of the decisions they make. He urged them to discover
a purpose beyond money, property or influence, and to make a difference with the abilities
and opportunities they have, whatever their circumstances &mdash; and to remain
compassionate, accountable, generous and teachable.</p>

<p>The graduates also heard an address on reality: to look beyond appearances and
assumptions, to accept their circumstances without abandoning their ambitions, and to help
shape a better society. We may not control where we are born, it reminded them, but we can
shape what we become.</p>

<h2>Best student: Rebecca Yeko</h2>
<p>The Chancellor handed a plaque to the best student, Rebecca Yeko, who graduated with a
cumulative grade point average (CGPA) of 4.75.</p>

<h2>From Juba to Kayunga</h2>
<p>The graduating class came from well beyond Kampala.</p>
<ul class="bullets">
  <li><strong>Tukube Alex Rombe</strong> travelled from South Sudan to receive his
      Master&rsquo;s in Educational Management and Planning, having raised the fees for
      his studies. He hopes to serve his community, and perhaps go on to a PhD.</li>
  <li><strong>Lam Guop Lam</strong>, also from South Sudan, graduated with a Master&rsquo;s
      in Public Administration and Management. He studied both in person in Uganda and
      online.</li>
  <li><strong>Najuma</strong>, a serving teacher in Kayunga district, graduated with a
      Bachelor of Education from the university&rsquo;s Kayunga branch. She appealed for
      teachers who upgrade to a bachelor&rsquo;s degree to benefit from their new
      qualification.</li>
</ul>

<p>Congratulations to every graduate, and to the families, sponsors and staff who saw
them through.</p>

<h2 id="gallery">Photographs from the day</h2>
<p class="muted">Select a photograph to see it larger.</p>
{gallery(G17_GALLERY)}

<p class="credit">Also reported by <a href="https://www.newvision.co.ug/category/education/over-2000-team-university-graduates-urged-to-NV_245029_112026" rel="noopener">New Vision</a>, 29 November 2026.</p>
{share(G17, G17_PLAIN)}
"""


# ---------------------------------------------------- UHPAB ASSESSMENT --
U_HEADLINE = "UHPAB approves Team University as an assessment centre for health students"
U_STANDFIRST = ("Health Sciences students are sitting their December 2026 national assessments "
                "at the university, after the Uganda Health Professions Assessment Board accepted "
                "Team University&rsquo;s request to host an assessment centre.")
U_DESCRIPTION = ("The Uganda Health Professions Assessment Board has approved Team University as an "
                 "assessment centre, starting with the December 2026 assessment series.")

U_BODY = f"""<p class="news-date">Health Sciences &middot; <time datetime="2026-12-08">8 December 2026</time></p>

<p class="lede">Team University has started running national assessments for its health
students, after approval from the Uganda Health Professions Assessment Board (UHPAB).</p>

<p>In a letter dated 3 December 2026, addressed to the Principal of Team University and
signed by Ms Helen Mukakarisa Kataratambi, the Board accepted the university&rsquo;s request
for an assessment centre at the university, and noted its view of the university&rsquo;s
work on assessment:</p>

<blockquote class="pull">
  <p>The Board &ldquo;appreciated Team University work on assessments standards.&rdquo;</p>
  <cite>Uganda Health Professions Assessment Board, 3 December 2026</cite>
</blockquote>

<h2>From the December 2026 series</h2>
<p>The approval begins with the December 2026 assessment series and covers every series
after it. The national assessments began on Monday 7 December 2026, and Team University
students are sitting them at the university&rsquo;s own centre.</p>

<h2>What it means for students</h2>
<p>With an assessment centre at the university, health students sit their board
assessments on the campus where they study, rather than travelling to another centre.</p>

<p>The National Council for Higher Education accredited Team University to teach health
sciences about three years ago. Where a programme is assessed by UHPAB, the board is named
in the <a href="programmes.html">programme listing</a>, so applicants know which award they
are working towards.</p>

<div class="callout">
  <h3>Study health sciences at Team</h3>
  <p>Programmes, entry requirements and practical placements are on the School of Health
     Sciences page.</p>
  <p><a class="btn btn--blue" href="faculty-health.html">School of Health Sciences</a>
     <a class="btn btn--line" href="admissions.html">How to apply</a></p>
</div>

<p class="credit">Also reported by <a href="https://www.informer.co.ug/team-university-starts-assessing-students-following-approval-from-uganda-health-professions-assessment-board/" rel="noopener">The Informer</a>, 8 December 2026.</p>
{share(UHPAB, U_HEADLINE)}
"""


def specs():
    return {
        G17: dict(
            title="17th Graduation: more than 2,000 graduates | Team University Kampala",
            og_title=G17_PLAIN,
            description=G17_DESCRIPTION,
            og_type="article",
            og_image="img/og-17th-graduation.jpg",
            og_image_alt="The high table at Team University's 17th Graduation, with the crest and the words 17th Graduation, 27 November 2026",
            jsonld=jsonld(G17, G17_PLAIN, G17_DESCRIPTION, "img/og-17th-graduation.jpg", "2026-11-27"),
            body=page_body(
                banner(G17_HEADLINE, G17_STANDFIRST,
                       [("News", "news.html"), ("17th Graduation",)],
                       image="grad17-high-table",
                       alt="The high table and the university mace at the 17th Graduation"),
                side(G17), G17_BODY,
                related([("news.html", "All news"),
                         ("programmes.html", "Every programme"),
                         ("admissions.html", "Apply for February 2027")])),
        ),
        UHPAB: dict(
            title="UHPAB approves Team University as an assessment centre | Team University Kampala",
            og_title=U_HEADLINE,
            description=U_DESCRIPTION,
            og_type="article",
            og_image="img/og-uhpab-assessment-centre.jpg",
            og_image_alt="Team University crest over the university building, with the words approved as an assessment centre for health students",
            jsonld=jsonld(UHPAB, U_HEADLINE, U_DESCRIPTION, "img/og-uhpab-assessment-centre.jpg", "2026-12-08"),
            body=page_body(
                banner(U_HEADLINE, U_STANDFIRST,
                       [("News", "news.html"), ("UHPAB assessment centre",)],
                       image="building-sky",
                       alt="The Team University building at Wood House, Mengo"),
                side(UHPAB), U_BODY,
                related([("faculty-health.html", "School of Health Sciences"),
                         ("news.html", "All news"),
                         ("admissions.html", "How to apply")])),
        ),
    }
