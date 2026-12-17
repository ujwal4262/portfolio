import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

def create_resume(output_filename):
    os.makedirs(os.path.dirname(output_filename), exist_ok=True)
    
    # Target 1-page compact margins
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=letter,
        leftMargin=32,
        rightMargin=32,
        topMargin=26,
        bottomMargin=26
    )
    
    styles = getSampleStyleSheet()
    
    # Custom Palette
    PRIMARY = colors.HexColor("#1e1b4b")   # Deep Indigo
    ACCENT = colors.HexColor("#4f46e5")    # Bright Indigo
    DARK_TEXT = colors.HexColor("#0f172a") # Charcoal
    MUTED_TEXT = colors.HexColor("#475569")# Muted Gray
    
    name_style = ParagraphStyle(
        'NameStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=22,
        textColor=PRIMARY,
        alignment=TA_CENTER
    )
    
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=12,
        textColor=ACCENT,
        alignment=TA_CENTER
    )
    
    contact_style = ParagraphStyle(
        'ContactStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.7,
        leading=11,
        textColor=MUTED_TEXT,
        alignment=TA_CENTER
    )
    
    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=12,
        textColor=PRIMARY,
        spaceAfter=2
    )
    
    body_style = ParagraphStyle(
        'BodyStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.7,
        leading=11,
        textColor=DARK_TEXT
    )
    
    bold_body = ParagraphStyle(
        'BoldBody',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.7,
        leading=11,
        textColor=DARK_TEXT
    )
    
    bullet_style = ParagraphStyle(
        'BulletStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.3,
        leading=10.5,
        textColor=DARK_TEXT,
        leftIndent=12
    )

    story = []
    
    # Header
    story.append(Paragraph("UJWAL YADAV", name_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph("L2 NETWORK & INFRASTRUCTURE SUPPORT ENGINEER | COMPUTER SCIENCE GRADUATE", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "<a href='tel:+9779811777551' color='#4f46e5'>+977 9811777551</a> &bull; "
        "<a href='mailto:callmeuzwal@gmail.com' color='#4f46e5'>callmeuzwal@gmail.com</a> &bull; "
        "<a href='https://github.com/ujwal4262' color='#4f46e5'>github.com/ujwal4262</a> &bull; "
        "Tikathali, Lalitpur, Nepal",
        contact_style
    ))
    story.append(Spacer(1, 5))
    story.append(HRFlowable(width="100%", thickness=1, color=ACCENT, spaceBefore=2, spaceAfter=6))
    
    # Summary
    story.append(Paragraph("PROFESSIONAL SUMMARY", section_heading))
    story.append(Paragraph(
        "Computer Science Engineering graduate with experience in L2 ISP/network support and a strong foundation in "
        "networking, troubleshooting, and IT infrastructure. Knowledgeable in TCP/IP, routing, switching, VLANs, "
        "fiber optics, server administration, and Linux fundamentals. Interested in data center operations, server "
        "hardware management, infrastructure monitoring, and critical facility management. A quick learner with strong "
        "problem-solving skills and a commitment to maintaining reliable, secure, and high-availability IT infrastructure.",
        body_style
    ))
    story.append(Spacer(1, 5))
    
    # Technical Skills
    story.append(Paragraph("TECHNICAL SKILLS", section_heading))
    skills_text = (
        "<b>Networking:</b> TCP/IP, VLAN, Routing, Switching, Subnetting, DNS, DHCP, PPPoE<br/>"
        "<b>ISP Operations:</b> GPON, EPON, OLT, ONU/ONT Troubleshooting, FTTH<br/>"
        "<b>Systems &amp; Virtualization:</b> Linux (Daily Use), Windows Server, Virtual Machines (VMs)<br/>"
        "<b>Infrastructure:</b> Server Hardware, RAID, Fiber Optics<br/>"
        "<b>Monitoring:</b> Network Monitoring, Incident Management, Root Cause Analysis (RCA)<br/>"
        "<b>Tools:</b> SecureCRT, Cisco Packet Tracer, Wireshark, Git, GitHub<br/>"
        "<b>Programming &amp; Databases:</b> Python, Java, JavaScript (ES6+), React.js, Node.js, MySQL, MongoDB"
    )
    story.append(Paragraph(skills_text, body_style))
    story.append(Spacer(1, 5))

    # Experience
    story.append(Paragraph("WORK EXPERIENCE", section_heading))
    exp_head = [
        Paragraph("<b>Level 2 Support Engineer (L2 Technical Support)</b><br/>WebSurfer Nepal Communication System Pvt. Ltd. &bull; Kathmandu, Nepal", bold_body),
        Paragraph("<font color='#475569'><b>2026 &ndash; Present</b></font>", ParagraphStyle('R_exp', parent=body_style, alignment=2, fontSize=8.5))
    ]
    t_exp = Table([exp_head], colWidths=[420, 120])
    t_exp.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0), ('TOPPADDING', (0,0), (-1,-1), 0), ('BOTTOMPADDING', (0,0), (-1,-1), 1)]))
    story.append(t_exp)
    story.append(Paragraph("&bull; Providing Level 2 technical troubleshooting for enterprise &amp; residential broadband, GPON/EPON/FTTH, VLAN, routing, and switching issues.", bullet_style))
    story.append(Paragraph("&bull; Monitoring core switches, OLTs, and ONU/ONT routers for latency degradation, packet drops, and link stability.", bullet_style))
    story.append(Paragraph("&bull; Performing incident management, root cause analysis (RCA), and collaborating with L3 network engineers and field transmission teams to resolve link outages and fiber faults.", bullet_style))
    story.append(Spacer(1, 5))

    # Daily Linux & VM Experience
    story.append(Paragraph("LINUX &amp; VIRTUALIZATION (DAILY EXPERIENCE)", section_heading))
    story.append(Paragraph("&bull; <b>Linux Administration:</b> Daily hands-on usage for CLI navigation, file/permission management, service &amp; process monitoring, and system log inspection.", bullet_style))
    story.append(Paragraph("&bull; <b>Virtual Machines (VMs):</b> Provisioning and managing guest VMs (OS installation, CPU/RAM/disk allocation, snapshots, and bridged/NAT virtual networking).", bullet_style))
    story.append(Paragraph("&bull; <b>Network &amp; Service Diagnostics:</b> Configuring SSH access, IP/DNS settings, and verifying port/network connectivity across virtualized Linux and Windows Server labs.", bullet_style))
    story.append(Spacer(1, 5))

    # Education
    story.append(Paragraph("EDUCATION", section_heading))
    edu_data = [
        [
            Paragraph("<b>Bachelor of Technology (B.Tech) in Computer Science and Engineering</b><br/>KIIT &ndash; Kalinga Institute of Industrial Technology, Bhubaneswar, India", body_style),
            Paragraph("<font color='#475569'><b>Graduation: 2026</b></font><br/><font color='#4f46e5'><b>CGPA: 7.65/10</b></font>", ParagraphStyle('R', parent=body_style, alignment=2))
        ]
    ]
    t_edu = Table(edu_data, colWidths=[410, 130])
    t_edu.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0), ('TOPPADDING', (0,0), (-1,-1), 0), ('BOTTOMPADDING', (0,0), (-1,-1), 1)]))
    story.append(t_edu)
    story.append(Paragraph("<b>Relevant Coursework:</b> Computer Networks &amp; Protocols, Data Structures &amp; Algorithms, DBMS, Cybersecurity Fundamentals, Software Engineering, Web Development.", ParagraphStyle('Sub', parent=body_style, fontSize=8.3, leading=10.5)))
    story.append(Spacer(1, 2))
    edu_hs = [
        [
            Paragraph("<b>+2 (Higher Secondary Education)</b> &bull; Trinity International SS &amp; College", body_style),
            Paragraph("<font color='#475569'><b>Graduation: 2022</b></font>", ParagraphStyle('R_hs', parent=body_style, alignment=2))
        ]
    ]
    t_edu_hs = Table(edu_hs, colWidths=[410, 130])
    t_edu_hs.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0), ('TOPPADDING', (0,0), (-1,-1), 0), ('BOTTOMPADDING', (0,0), (-1,-1), 1)]))
    story.append(t_edu_hs)
    story.append(Spacer(1, 4))
    
    # Projects
    story.append(Paragraph("FEATURED PROJECTS", section_heading))
    
    projects_list = [
        ("Budget Tracking Application", "React.js, Node.js, Express.js, MongoDB", "Full-Stack", [
            "Built a full-stack personal finance web application featuring secure JWT user authentication and expense categorization.",
            "Designed interactive data visualization charts for monthly spending trends and automated budget threshold warnings."
        ]),
        ("AI Career & Mental Health Assistant", "React.js, Node.js, Express.js, Python Flask, ML", "Full-Stack / ML", [
            "Architected a multi-service platform connecting a React client, Express API gateway, and Python Flask ML microservice.",
            "Integrated natural language processing models to deliver personalized career roadmaps and student support guidance."
        ]),
        ("Heart Disease Prediction System", "Python, Scikit-learn, Pandas, NumPy, Flask", "Machine Learning", [
            "Trained and evaluated machine learning classification models (Random Forest) on clinical patient diagnostic datasets.",
            "Deployed a lightweight Flask web API endpoint for fast real-time cardiovascular disease risk assessments."
        ])
    ]
    
    for title, tech, category, points in projects_list:
        p_head = [
            Paragraph(f"<b>{title}</b> &bull; <font color='#4f46e5'><i>{tech}</i></font>", bold_body),
            Paragraph(f"<font color='#475569'><i>{category}</i></font>", ParagraphStyle('R2', parent=body_style, alignment=2, fontSize=8))
        ]
        t_proj = Table([p_head], colWidths=[420, 120])
        t_proj.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0), ('TOPPADDING', (0,0), (-1,-1), 0), ('BOTTOMPADDING', (0,0), (-1,-1), 1)]))
        story.append(t_proj)
        for pt in points:
            story.append(Paragraph(f"&bull; {pt}", bullet_style))
        story.append(Spacer(1, 2))
        
    story.append(Spacer(1, 3))
    
    # Certifications
    story.append(Paragraph("CERTIFICATIONS", section_heading))
    story.append(Paragraph("<b>Advanced Cybersecurity</b> &ndash; Cisco Networking Academy (2025)", body_style))
    story.append(Paragraph("&bull; Advanced training in network defense, threat detection, endpoint security, access control, and incident response.", bullet_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph("<b>Introduction to Cybersecurity</b> &ndash; Cisco Networking Academy (2025)", body_style))
    story.append(Paragraph("&bull; Training covering network defense fundamentals, risk management, data privacy, and threat analysis.", bullet_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph("<b>Cisco Packet Tracer / Networking Basics</b> &ndash; Cisco Networking Academy (2025)", body_style))
    story.append(Paragraph("&bull; Hands-on certification in network simulation, router/switch configuration, IP subnetting, and protocol troubleshooting.", bullet_style))
    
    doc.build(story)
    print(f"Resume generated successfully at {output_filename} ({doc.page} page(s))")

if __name__ == "__main__":
    create_resume("d:/portfolio/src/assets/resume.pdf")
    create_resume("d:/portfolio/public/resume.pdf")
