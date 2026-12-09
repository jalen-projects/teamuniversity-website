"""
BUILD THE SITE'S MEDIA
======================
Takes the university's own photographs and video out of the Desktop working
folders and produces what a web page should actually be served: several widths
of each image, WebP beside JPEG, and nothing larger than it needs to be.

Run from the site root:

    python _src/build_media.py

Why widths rather than one big file: a phone on Ugandan mobile data should
fetch the 640px copy, not the 1600px one meant for a desktop banner. The
`srcset` in the HTML does the choosing; this script provides the choices.

Why WebP *beside* JPEG rather than instead of it: WebP is a third of the size
and every current browser reads it, but the JPEG costs little to keep and is
what an old handset falls back to. `<picture>` serves whichever the browser
says it can read.

The video is copied, not transcoded — there is no ffmpeg on this machine. Only
clips small enough to serve honestly are copied at all; the rest are listed at
the end so somebody can compress them properly before they go anywhere near a
home page.
"""

import os
import shutil
import sys

from PIL import Image, ImageFilter, ImageStat

SOURCE = r"C:\Users\MBABAZI VERONICA\Desktop\DESIGNS"
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(SITE, "img")
VIDEO = os.path.join(SITE, "video")

# The widths the layout actually asks for: a phone, a tablet, a laptop, and a
# wide banner. More than four is bytes nobody downloads.
WIDTHS = [640, 1000, 1400, 1920]

# (source file, output stem, how it is used)
PHOTOS = [
    (r"TEAM\team1.jpg", "campus-life", "students on campus"),
    (r"TEAM\team 2.jpg", "campus-walk", "the walkway"),
    (r"TEAM\team 3.jpg", "campus-group", "students together"),
    (r"TEAM\team 4.jpg", "campus-study", "study"),
    (r"Graduation 1.png", "graduation-1", "graduation"),
    (r"Graduation 2.png", "graduation-2", "graduation"),
    (r"Graduation 3.png", "graduation-3", "graduation"),
    (r"cloud image.jpg", "technology", "computing and technology"),
    (r"Prof Lutalo Bbosa 2.jpg", "vc-lutalo-bbosa", "the Vice Chancellor"),
    # 2026-11 redesign: the university's own 2560px photographs, downloaded
    # from the media library of teamuniversity.ac.ug (the old WordPress uploads).
    (r"TEAM\web-2026\hero-graduands.jpg", "hero-graduands", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\building-sky.jpg", "building-sky", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\ceremony-mace.jpg", "ceremony-mace", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\grads-walk.jpg", "grads-walk", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\building-front.jpg", "building-front", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\fbm-tent.jpg", "fbm-tent", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\fss-tent.jpg", "fss-tent", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\dignitaries.jpg", "dignitaries", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\procession.jpg", "procession", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\graduands-seated.jpg", "graduands-seated", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\graduands-smile.jpg", "graduands-smile", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\student-speaker.jpg", "student-speaker", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\students-audience.jpg", "students-audience", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\library-study.jpg", "library-study", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\students-building.jpg", "students-building", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\students-line.jpg", "students-line", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\guests.jpg", "guests", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\classroom.jpg", "classroom", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\vip-tent.jpg", "vip-tent", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\graduates-line.jpg", "graduates-line", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\academic-procession.jpg", "academic-procession", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\graduand-carpet.jpg", "graduand-carpet", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\staff-1.jpg", "staff-1", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\staff-2.jpg", "staff-2", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\staff-3.jpg", "staff-3", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\staff-4.jpg", "staff-4", "teamuniversity.ac.ug photo library"),
    (r"TEAM\web-2026\conf-ai.jpg", "conf-ai", "teamuniversity.ac.ug photo library"),
]

# 17th Graduation, 27 November 2026 — the university photographer's set as
# shared on WhatsApp. The three hero photographs get every width; the rest are
# gallery pictures on the news story and only ever need a phone-sized copy and
# one for the enlarged view, so they stop at 1000px.
GRAD17 = r"TEAM\17TH GRADUATION"
GALLERY_WIDTHS = [640, 1000]
GRAD17_PHOTOS = [
    # (source file, output stem, widths)
    ("WhatsApp Image 2026-11-27 at 12.29.38.jpeg", "grad17-high-table", WIDTHS),
    ("WhatsApp Image 2026-11-27 at 12.29.37.jpeg", "grad17-procession", WIDTHS),
    ("WhatsApp Image 2026-11-27 at 12.29.37 (1).jpeg", "grad17-academics", WIDTHS),
    ("PROFESSOR. TARSIS BAZANA KABWEGYERE.jpeg", "grad17-chancellor", GALLERY_WIDTHS),
    ("Dr.E.James Ssegawa_Academic Registrar.jpeg", "grad17-registrar", GALLERY_WIDTHS),
    ("WhatsApp Image 2026-11-27 at 12.29.34 (1).jpeg", "grad17-address", GALLERY_WIDTHS),
    ("WhatsApp Image 2026-11-27 at 12.29.35.jpeg", "grad17-stage", GALLERY_WIDTHS),
    ("WhatsApp Image 2026-11-27 at 12.29.40.jpeg", "grad17-seated", GALLERY_WIDTHS),
    ("WhatsApp Image 2026-11-27 at 12.29.34.jpeg", "grad17-lectern", GALLERY_WIDTHS),
    ("WhatsApp Image 2026-11-27 at 12.29.39 (1).jpeg", "grad17-speaker", GALLERY_WIDTHS),
    ("WhatsApp Image 2026-11-27 at 12.29.39 (2).jpeg", "grad17-clergy", GALLERY_WIDTHS),
    ("WhatsApp Image 2026-11-27 at 12.36.51.jpeg", "grad17-graduate", GALLERY_WIDTHS),
]

# Only what is small enough to autoplay behind a hero without costing a
# visitor their bundle. A 65 MB clip is not a background, it is a download.
VIDEOS = [
    # The university's own graduation footage, restored at the school's
    # request. It plays at half speed (see js/home.js) because the cutting is
    # fast, and it sits in the right-hand panel of a split hero rather than
    # full-bleed under a dark scrim — so no part of the page has to be
    # darkened to make text readable over it.
    (r"Graduation Video.mp4", "graduation.mp4", 6),
]


def ensure(path):
    os.makedirs(path, exist_ok=True)


def trim_blank_top(image):
    """Cut away a burnt-out white band across the top of a photograph (a
    sunlit tent roof, overexposed sky). On a page it reads as a gap, not as
    part of the picture."""
    grey = image.convert("L")
    top = 0
    for y in range(0, image.height // 3, 4):
        if ImageStat.Stat(grey.crop((0, y, image.width, y + 4))).mean[0] < 240:
            break
        top = y + 4
    return image.crop((0, top, image.width, image.height)) if top else image


def process_photo(source, stem, note, widths=None, trim=False):
    """One photograph at every width the page can ask for, JPEG and WebP."""
    widths = widths or WIDTHS
    if not os.path.exists(source):
        return f"  ! missing: {source}"
    with Image.open(source) as original:
        original = original.convert("RGB")
        if trim:
            original = trim_blank_top(original)
        made = []
        for width in widths:
            # Never upscale. Blowing a 1000px photo up to 1920 adds bytes and
            # softness and not one pixel of detail.
            if original.width < width and width != widths[0]:
                continue
            height = round(original.height * width / original.width)
            resized = original.resize((width, height), Image.LANCZOS)
            resized.save(os.path.join(IMG, f"{stem}-{width}.jpg"),
                         "JPEG", quality=82, optimize=True, progressive=True)
            resized.save(os.path.join(IMG, f"{stem}-{width}.webp"),
                         "WEBP", quality=80, method=6)
            made.append(width)

        # A tiny blurred copy, inlined as the background of the image's own
        # box, so a slow connection shows the shape of the photograph rather
        # than a grey rectangle while the real one arrives.
        thumb = original.resize((20, max(round(20 * original.height / original.width), 1)))
        thumb = thumb.filter(ImageFilter.GaussianBlur(1))
        thumb.save(os.path.join(IMG, f"{stem}-blur.jpg"), "JPEG", quality=40)
        return f"  {stem}: {', '.join(str(w) for w in made)}  ({note})"


def process_video(source, name, budget_mb):
    if not os.path.exists(source):
        return f"  ! missing: {source}"
    size = os.path.getsize(source) / (1024 * 1024)
    if size > budget_mb:
        return (f"  ! {name} is {size:.1f} MB, over the {budget_mb} MB budget — "
                f"compress it before using it")
    shutil.copy2(source, os.path.join(VIDEO, name))
    return f"  {name}: {size:.1f} MB"


def grad17_only():
    """Just the 17th Graduation set, without re-encoding every older photo."""
    ensure(IMG)
    for name, stem, widths in GRAD17_PHOTOS:
        print(process_photo(os.path.join(SOURCE, GRAD17, name), stem, "17th graduation", widths, trim=True))


def main():
    ensure(IMG)
    ensure(VIDEO)
    print("Photographs")
    for relative, stem, note in PHOTOS:
        print(process_photo(os.path.join(SOURCE, relative), stem, note))
    print("17th Graduation")
    for name, stem, widths in GRAD17_PHOTOS:
        print(process_photo(os.path.join(SOURCE, GRAD17, name), stem, "17th graduation", widths, trim=True))
    print("Video")
    for relative, name, budget in VIDEOS:
        print(process_video(os.path.join(SOURCE, relative), name, budget))
    print("\nDone. Anything marked ! was skipped and is not on the site.")


if __name__ == "__main__":
    sys.exit(grad17_only() if "--grad17" in sys.argv else main())
