# -*- coding: utf-8 -*-
"""
Generate CV PDF matching the LEN Internship Daftar Riwayat Hidup template,
filled with Dicky Aldian Pratama's data.
"""

import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm, cm
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, HRFlowable, KeepTogether
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ============================================================
# CONFIG
# ============================================================
OUTPUT_PATH = r"D:\CV DICKY\CV_Dicky_Aldian_Pratama.pdf"
PHOTO_PATH = r"D:\CV DICKY\photo.jpg"

PAGE_W, PAGE_H = A4  # 210mm x 297mm
MARGIN = 2 * cm

# Colors
HEADER_BG = colors.HexColor("#1B3A5C")
HEADER_TEXT = colors.white
SECTION_BG = colors.HexColor("#2C5F8A")
SECTION_TEXT = colors.white
TABLE_HEADER_BG = colors.HexColor("#D6E4F0")
TABLE_ALT_BG = colors.HexColor("#F2F7FB")
BORDER_COLOR = colors.HexColor("#2C5F8A")
ACCENT = colors.HexColor("#2C5F8A")

# ============================================================
# STYLES
# ============================================================
styles = getSampleStyleSheet()

style_title = ParagraphStyle(
    'CVTitle', parent=styles['Title'],
    fontSize=18, leading=22, textColor=HEADER_TEXT,
    alignment=TA_CENTER, spaceAfter=2,
    fontName='Helvetica-Bold'
)

style_subtitle = ParagraphStyle(
    'CVSubtitle', parent=styles['Normal'],
    fontSize=11, leading=14, textColor=colors.HexColor("#B8D4E8"),
    alignment=TA_CENTER, spaceAfter=4,
    fontName='Helvetica'
)

style_section = ParagraphStyle(
    'SectionHeader', parent=styles['Heading2'],
    fontSize=11, leading=14, textColor=SECTION_TEXT,
    fontName='Helvetica-Bold', spaceAfter=0, spaceBefore=0,
    leftIndent=4,
)

style_label = ParagraphStyle(
    'Label', parent=styles['Normal'],
    fontSize=9, leading=13, textColor=colors.HexColor("#333333"),
    fontName='Helvetica-Bold',
)

style_value = ParagraphStyle(
    'Value', parent=styles['Normal'],
    fontSize=9, leading=13, textColor=colors.HexColor("#222222"),
    fontName='Helvetica',
)

style_sublabel = ParagraphStyle(
    'SubLabel', parent=styles['Normal'],
    fontSize=7.5, leading=10, textColor=colors.HexColor("#777777"),
    fontName='Helvetica-Oblique',
)

style_table_header = ParagraphStyle(
    'TableHeader', parent=styles['Normal'],
    fontSize=8, leading=11, textColor=colors.HexColor("#1B3A5C"),
    fontName='Helvetica-Bold', alignment=TA_CENTER,
)

style_table_cell = ParagraphStyle(
    'TableCell', parent=styles['Normal'],
    fontSize=8, leading=11, textColor=colors.HexColor("#333333"),
    fontName='Helvetica',
)

style_table_cell_center = ParagraphStyle(
    'TableCellCenter', parent=style_table_cell,
    alignment=TA_CENTER,
)

style_small_italic = ParagraphStyle(
    'SmallItalic', parent=styles['Normal'],
    fontSize=7, leading=10, textColor=colors.HexColor("#999999"),
    fontName='Helvetica-Oblique',
)

style_body = ParagraphStyle(
    'Body', parent=styles['Normal'],
    fontSize=9, leading=13, textColor=colors.HexColor("#333333"),
    fontName='Helvetica', alignment=TA_JUSTIFY,
)

style_sign = ParagraphStyle(
    'Sign', parent=styles['Normal'],
    fontSize=9, leading=13, textColor=colors.HexColor("#333333"),
    fontName='Helvetica', alignment=TA_CENTER,
)

# ============================================================
# HELPER FUNCTIONS
# ============================================================
def section_header(text_id, text_en=""):
    """Create a colored section header bar."""
    content = f"{text_id}"
    if text_en:
        content += f"<br/><font size='7' color='#B8D4E8'><i>{text_en}</i></font>"
    para = Paragraph(content, style_section)
    t = Table([[para]], colWidths=[PAGE_W - 2 * MARGIN])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), SECTION_BG),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('ROUNDEDCORNERS', [3, 3, 3, 3]),
    ]))
    return t


def label_value_row(label, value, label_en=""):
    """Create a label: value row."""
    lbl = f"<b>{label}</b>"
    if label_en:
        lbl += f"<br/><font size='7' color='#999999'><i>{label_en}</i></font>"
    return [Paragraph(lbl, style_label), Paragraph(str(value), style_value)]


def make_table(headers, rows, col_widths=None):
    """Create a styled table with headers and data rows."""
    w = PAGE_W - 2 * MARGIN
    if col_widths is None:
        n = len(headers)
        col_widths = [w / n] * n

    header_cells = [Paragraph(h, style_table_header) for h in headers]
    data = [header_cells]
    for row in rows:
        data.append([Paragraph(str(c), style_table_cell) for c in row])

    t = Table(data, colWidths=col_widths, repeatRows=1)
    style_cmds = [
        ('BACKGROUND', (0, 0), (-1, 0), TABLE_HEADER_BG),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor("#1B3A5C")),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#B0C4DE")),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('ALIGN', (0, 0), (0, -1), 'CENTER'),
    ]
    # Alternate row colors
    for i in range(1, len(data)):
        if i % 2 == 0:
            style_cmds.append(('BACKGROUND', (0, i), (-1, i), TABLE_ALT_BG))
    t.setStyle(TableStyle(style_cmds))
    return t


# ============================================================
# BUILD PDF
# ============================================================
def build_cv():
    doc = SimpleDocTemplate(
        OUTPUT_PATH,
        pagesize=A4,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
        title="Daftar Riwayat Hidup - Dicky Aldian Pratama",
        author="Dicky Aldian Pratama",
    )

    story = []
    W = PAGE_W - 2 * MARGIN

    # ─────────────────────────────────────────────
    # HEADER with Photo
    # ─────────────────────────────────────────────
    # Photo
    photo = None
    if os.path.exists(PHOTO_PATH):
        photo = Image(PHOTO_PATH, width=3 * cm, height=4 * cm)

    header_title = Paragraph("DAFTAR RIWAYAT HIDUP", style_title)
    header_sub = Paragraph("CURRICULUM VITAE", style_subtitle)

    if photo:
        header_content = Table(
            [[photo, [header_title, Spacer(1, 4), header_sub]]],
            colWidths=[3.5 * cm, W - 3.5 * cm],
        )
    else:
        header_content = Table(
            [[[header_title, Spacer(1, 4), header_sub]]],
            colWidths=[W],
        )

    header_content.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), HEADER_BG),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('LEFTPADDING', (0, 0), (0, 0), 10),
        ('RIGHTPADDING', (-1, -1), (-1, -1), 10),
    ]))
    story.append(header_content)
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # POSISI YANG DILAMAR
    # ─────────────────────────────────────────────
    pos_data = [
        [Paragraph("<b>Posisi yang dilamar / <i>Position Applied For</i></b>", style_label),
         Paragraph(": Pengembangan Solusi Berbasis IoT (Internet of Things) / Network Maintenance", style_value)]
    ]
    pos_t = Table(pos_data, colWidths=[6 * cm, W - 6 * cm])
    pos_t.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(pos_t)
    story.append(Spacer(1, 6))

    # ─────────────────────────────────────────────
    # IDENTITAS PRIBADI
    # ─────────────────────────────────────────────
    story.append(section_header("IDENTITAS PRIBADI", "Personal Particulars"))
    story.append(Spacer(1, 6))

    personal_data = [
        ["Nama Lengkap / <i>Full Name</i>", ": Dicky Aldian Pratama"],
        ["Nama Panggilan / <i>Nick Name</i>", ": Dicky"],
        ["Tanggal Lahir (Umur) / <i>Date of Birth (Age)</i>", ": 14 November 2002 (22 Tahun)"],
        ["Jenis Kelamin / <i>Sex</i>", ": Laki-laki / Male"],
        ["Agama / <i>Religion</i>", ": Islam"],
        ["Tempat Lahir / <i>Place of Birth</i>", ": Pekanbaru, Riau"],
        ["Kewarganegaraan / <i>Nationality</i>", ": Indonesia"],
        ["Alamat Domisili / <i>Domicile Address</i>", ": Jl. Harapan Jaya No. 17B, Kel. Labuh Baru Barat, Kec. Payung Sekaki, Pekanbaru, Riau"],
        ["NIM / <i>Student ID</i>", ": 230401187"],
        ["No. Telp / WhatsApp / <i>Phone Number</i>", ": 083199116298"],
        ["Alamat Email / <i>Email Address</i>", ": bgdicky123@gmail.com"],
        ["Riwayat Penyakit / <i>Medical History</i>", ": Tidak ada / None"],
    ]

    for label, value in personal_data:
        row = Table(
            [[Paragraph(f"<b>{label}</b>", style_label),
              Paragraph(value, style_value)]],
            colWidths=[7.5 * cm, W - 7.5 * cm]
        )
        row.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('TOPPADDING', (0, 0), (-1, -1), 2),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ]))
        story.append(row)

    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # AKUN MEDIA SOSIAL
    # ─────────────────────────────────────────────
    story.append(section_header("AKUN MEDIA SOSIAL", "Social Media Accounts"))
    story.append(Spacer(1, 6))

    social_headers = ["No", "Media Sosial\nSocial Media", "Nama Akun / Link\nAccount Name / Link"]
    social_rows = [
        ["1", "GitHub", "github.com/dickyaldianpratama"],
        ["2", "Instagram", "@aldianpratama"],
        ["3", "WhatsApp", "+62 831-9911-6298"],
    ]
    story.append(make_table(social_headers, social_rows, [1.2*cm, 3.5*cm, W - 4.7*cm]))
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # PENDIDIKAN FORMAL
    # ─────────────────────────────────────────────
    story.append(section_header("PENDIDIKAN FORMAL", "Formal Education"))
    story.append(Spacer(1, 6))

    edu_headers = [
        "Nama Sekolah / Perguruan Tinggi\nName of School / College",
        "Dari - Sampai\nFrom - To",
        "Jurusan\nSubject",
        "Tingkat/Gelar\nDegree Level"
    ]
    edu_rows = [
        ["SDN 168 Pekanbaru", "2009 – 2015", "-", "SD"],
        ["SMPN 18 Pekanbaru", "2015 – 2018", "-", "SMP"],
        ["MAN Asahan", "2018 – 2021", "IPA", "SMA/MA"],
        ["Universitas Muhammadiyah Riau (UMRI)", "2022 – Sekarang\n(Semester 6)", "Informatic Engineering\n(Teknik Informatika)", "S1 (Ongoing)"],
    ]
    story.append(make_table(edu_headers, edu_rows, [5.5*cm, 3*cm, 4*cm, W-12.5*cm]))
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # PENGALAMAN AKADEMIS / PORTFOLIO
    # ─────────────────────────────────────────────
    story.append(section_header(
        "PENGALAMAN AKADEMIS DAN PORTOFOLIO KARYA",
        "Academic Experience and Portfolio"
    ))
    story.append(Spacer(1, 6))

    exp_headers = [
        "Nama Proyek / Portofolio\nProject / Portfolio Name",
        "Dari - Sampai\nFrom - To",
        "Tugas & Tanggung Jawab Utama\nMain Responsibility",
        "Ket.\nRemark"
    ]
    exp_rows = [
        [
            "Photobooth Registration &\nPayment System",
            "Feb 2026 –\nMay 2026",
            "Web-based registration platform using Laravel & JavaScript with QR code generation and automated payment polling.",
            "Independent"
        ],
        [
            "Cloud-Integrated Image\nGallery App",
            "Feb 2026 –\nMay 2026",
            "Flutter mobile app fetching media from Google Drive API using Service Account authentication.",
            "Independent"
        ],
        [
            "Admin Dashboard Platform",
            "Feb 2026 –\nMay 2026",
            "Laravel Sanctum token-based auth + GetX reactive state management admin dashboard.",
            "Independent"
        ],
        [
            "Network Traffic Analysis\n& Security Audit",
            "2026",
            "Wireshark packet analysis, Private DNS (DoT) configuration, HTTPS/TLS verification.",
            "Research"
        ],
        [
            "Smart IoT Embedded\nSystem",
            "2026",
            "ESP32/NodeMCU firmware (C/C++), MQTT protocol, Flutter mobile dashboard integration via GetX.",
            "Independent"
        ],
    ]
    story.append(make_table(exp_headers, exp_rows, [4.5*cm, 2.3*cm, 7.5*cm, W-14.3*cm]))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "<i>*) Portofolio karya yang sesuai dengan posisi pekerjaan yang dilamar.</i>",
        style_small_italic
    ))
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # PENDIDIKAN LAIN (PELATIHAN, KURSUS, SERTIFIKASI)
    # ─────────────────────────────────────────────
    story.append(section_header(
        "PENDIDIKAN LAIN (PELATIHAN, KURSUS, SERTIFIKASI)",
        "Other Education (Training, Course, Certification)"
    ))
    story.append(Spacer(1, 6))

    cert_headers = [
        "Nama Pelatihan / Sertifikasi\nTraining / Certification Name",
        "Dari - Sampai\nFrom - To",
        "Instansi Penerbit\nPublishing Institute",
        "Ket.\nRemark"
    ]
    cert_rows = [
        ["Kelas Cyber Security", "2025 – 2026", "dibimbing.id", "Completed"],
        ["TOEFL Certificate", "2025", "INEO Academy", "Certified"],
    ]
    story.append(make_table(cert_headers, cert_rows, [5*cm, 2.5*cm, 4*cm, W-11.5*cm]))
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # BAHASA YANG DIKUASAI
    # ─────────────────────────────────────────────
    story.append(section_header("BAHASA YANG DIKUASAI", "Language Proficiency"))
    story.append(Spacer(1, 6))

    lang_headers = ["Bahasa / Language", "Lisan / Oral", "Tulisan / Written"]
    lang_rows = [
        ["1. Bahasa Indonesia", "Aktif / Active", "Aktif / Active"],
        ["2. English", "Intermediate", "Intermediate (TOEFL Certified)"],
    ]
    story.append(make_table(lang_headers, lang_rows, [5*cm, 4*cm, W-9*cm]))
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # APLIKASI / KEAHLIAN
    # ─────────────────────────────────────────────
    story.append(section_header(
        "APLIKASI / KEAHLIAN PENUNJANG PEKERJAAN",
        "Mastered Job Support Applications & Skills"
    ))
    story.append(Spacer(1, 6))

    skill_headers = [
        "No",
        "Kategori Keahlian / Skill Category",
        "Aplikasi / Keahlian\nApplications / Skills",
        "Level\n(1–10)"
    ]
    skill_rows = [
        ["1", "Mobile Development",
         "Flutter (Dart), GetX State Management, Android Studio, WebView Integration, Mobile UI/UX", "8"],
        ["2", "Web & Backend Development",
         "Laravel (PHP), RESTful API, Laravel Sanctum (Token Auth), JavaScript, Node.js", "8"],
        ["3", "DevOps & Databases",
         "Docker, Nginx, MySQL, Git/GitHub, Cloud Shell Environment", "7"],
        ["4", "Network Security & Pentesting",
         "Nmap, Wireshark, Vulnerability Assessment, MitM Defense, DNS over TLS, HTTPS/TLS", "7"],
        ["5", "Internet of Things (IoT)",
         "ESP32, NodeMCU, Embedded C/C++, MQTT Protocol, HW-SW Integration", "8"],
        ["6", "Digital Design & Motion",
         "CorelDRAW (Vector Graphics, Extrude & Bevel), Adobe Animate (Keyframing & Audio Sync)", "7"],
    ]
    story.append(make_table(skill_headers, skill_rows, [1*cm, 4*cm, 9*cm, W-14*cm]))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "<i>*) Kompetensi teknis yang relevan dengan posisi yang dilamar.</i>",
        style_small_italic
    ))
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # NILAI DAN VISI PRIBADI
    # ─────────────────────────────────────────────
    story.append(section_header("NILAI DAN VISI PRIBADI", "Personal Values and Vision"))
    story.append(Spacer(1, 6))

    vision_text = """
    <b>Nilai Pribadi:</b> Integritas, Disiplin, Adaptif, Inovatif, dan Bertanggung Jawab.<br/><br/>
    <b>Visi Pribadi:</b> Menjadi seorang profesional IT yang mampu membangun solusi teknologi yang aman, 
    skalabel, dan berdampak positif bagi masyarakat global. Berkomitmen untuk terus belajar dan 
    berkontribusi dalam bidang software engineering, IoT, dan cybersecurity.
    """
    vision_t = Table(
        [[Paragraph(vision_text.strip(), style_body)]],
        colWidths=[W]
    )
    vision_t.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#B0C4DE")),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('BACKGROUND', (0, 0), (-1, -1), TABLE_ALT_BG),
    ]))
    story.append(vision_t)
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # PENGHARGAAN / PENCAPAIAN
    # ─────────────────────────────────────────────
    story.append(section_header("PENGHARGAAN / PENCAPAIAN", "Awards / Achievements"))
    story.append(Spacer(1, 6))

    award_headers = ["No", "Jenis Penghargaan\nType of Award", "Tingkat\nLevel", "Diberikan Oleh\nAwarded By", "Tahun\nYear"]
    award_rows = [
        ["1", "TOEFL Certificate", "Nasional", "INEO Academy", "2025"],
        ["2", "Cyber Security Course Completion", "Nasional", "dibimbing.id", "2025-2026"],
    ]
    story.append(make_table(award_headers, award_rows, [1*cm, 5*cm, 2.5*cm, 4*cm, W-12.5*cm]))
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # KELEBIHAN & KELEMAHAN
    # ─────────────────────────────────────────────
    story.append(section_header(
        "KELEBIHAN DAN KELEMAHAN",
        "Strengths and Weaknesses"
    ))
    story.append(Spacer(1, 6))

    sw_data = [
        [
            Paragraph("<b>Kelebihan / <i>Strengths</i></b>", style_table_header),
            Paragraph("<b>Kelemahan / <i>Weaknesses</i></b>", style_table_header),
        ],
        [
            Paragraph(
                "• Analytical Problem Solving – Kemampuan menganalisa masalah secara sistematis<br/>"
                "• Adaptability – Cepat menyesuaikan diri dengan teknologi dan lingkungan baru<br/>"
                "• Technical Communication – Mampu mengkomunikasikan konsep teknis secara efektif<br/>"
                "• Critical Thinking – Berpikir kritis dalam menyelesaikan masalah<br/>"
                "• Agile/XP Methodology – Terbiasa bekerja dengan metodologi Agile",
                style_table_cell
            ),
            Paragraph(
                "• Perfeksionis – Terkadang menghabiskan waktu terlalu lama untuk detail<br/>"
                "• Terlalu fokus pada hal teknis – Perlu lebih mengembangkan soft skill manajemen<br/>"
                "• Pengalaman kerja formal masih terbatas – Terus meningkatkan melalui proyek independen",
                style_table_cell
            ),
        ]
    ]
    sw_t = Table(sw_data, colWidths=[W / 2, W / 2])
    sw_t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), TABLE_HEADER_BG),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#B0C4DE")),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(sw_t)
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # KEGIATAN DI LUAR PEKERJAAN & HOBBY
    # ─────────────────────────────────────────────
    story.append(section_header(
        "KEGIATAN DI LUAR PEKERJAAN",
        "Activities Outside the Job"
    ))
    story.append(Spacer(1, 6))

    activities_text = """
    <b>Hobby:</b> Coding, membaca artikel teknologi, eksperimen IoT hardware, riset keamanan jaringan, 
    desain grafis, bermain game.<br/><br/>
    <b>Kegiatan lainnya:</b> Mengikuti komunitas developer online, berkontribusi dalam proyek open source, 
    mempelajari teknologi baru secara otodidak, mengikuti webinar dan workshop IT.
    """
    act_t = Table(
        [[Paragraph(activities_text.strip(), style_body)]],
        colWidths=[W]
    )
    act_t.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#B0C4DE")),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('BACKGROUND', (0, 0), (-1, -1), TABLE_ALT_BG),
    ]))
    story.append(act_t)
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # ORGANISASI
    # ─────────────────────────────────────────────
    story.append(section_header(
        "ORGANISASI",
        "Organizations (Social, Professional, Formal, Non Formal, etc)"
    ))
    story.append(Spacer(1, 6))

    org_headers = [
        "Nama Organisasi\nName of Organization",
        "Jabatan\nPosition Held",
        "Periode (Dari – Sampai)\nPeriod (From – To)"
    ]
    org_rows = [
        ["-", "-", "-"],
    ]
    story.append(make_table(org_headers, org_rows, [6*cm, 4.5*cm, W-10.5*cm]))
    story.append(Spacer(1, 8))

    # ─────────────────────────────────────────────
    # PENGALAMAN KERJA
    # ─────────────────────────────────────────────
    story.append(section_header("PENGALAMAN KERJA", "Work Experience"))
    story.append(Spacer(1, 6))

    work_headers = [
        "No",
        "Posisi / Jabatan\nPosition",
        "Perusahaan / Instansi\nCompany",
        "Periode\nPeriod",
        "Deskripsi\nDescription"
    ]
    work_rows = [
        ["1", "Satuan Pengamanan\n(Security Officer)",
         "Jl. Jendral Sudirman,\nPekanbaru", "1 Tahun",
         "Bertanggung jawab atas keamanan dan ketertiban lingkungan kerja. Mengembangkan disiplin tinggi, kesadaran situasional, kemampuan komunikasi profesional, dan pola pikir keamanan."],
        ["2", "Full-Stack Mobile\nDeveloper",
         "Independent\nProject", "Feb 2026 –\nMay 2026",
         "Membangun sistem web & mobile end-to-end: registrasi, pembayaran QR, galeri cloud, admin dashboard, IoT dashboard."],
    ]
    story.append(make_table(work_headers, work_rows, [1*cm, 3.5*cm, 3*cm, 2.5*cm, W-10*cm]))
    story.append(Spacer(1, 10))

    # ─────────────────────────────────────────────
    # PERNYATAAN
    # ─────────────────────────────────────────────
    story.append(HRFlowable(width="100%", thickness=1, color=BORDER_COLOR, spaceAfter=8))

    disclaimer = """
    Bila di kemudian hari data-data yang diberikan ternyata tidak benar, saya bertanggung jawab penuh 
    dan bersedia dijatuhi sanksi menurut peraturan yang berlaku di perusahaan.<br/><br/>
    <i>If in the future the information given above turns out to be false, I am prepared to assume 
    responsibility and should accept any sanction against me according to the company regulation.</i>
    """
    story.append(Paragraph(disclaimer.strip(), style_body))
    story.append(Spacer(1, 20))

    # Signature
    sign_data = [
        ["", Paragraph("Pekanbaru, Juli 2026", style_sign)],
        ["", Spacer(1, 50)],
        ["", Paragraph("<b>Dicky Aldian Pratama</b>", style_sign)],
        ["", Paragraph("<i>(Tanda tangan pelamar / Applicant's signature)</i>", ParagraphStyle(
            'SignSub', parent=style_sign, fontSize=7, textColor=colors.HexColor("#999999"),
            fontName='Helvetica-Oblique'
        ))],
    ]
    sign_t = Table(sign_data, colWidths=[W * 0.55, W * 0.45])
    sign_t.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(sign_t)

    # BUILD
    doc.build(story)
    print(f"\n[OK] PDF berhasil dibuat: {OUTPUT_PATH}")
    print(f"     Ukuran: {os.path.getsize(OUTPUT_PATH):,} bytes")


if __name__ == "__main__":
    build_cv()
