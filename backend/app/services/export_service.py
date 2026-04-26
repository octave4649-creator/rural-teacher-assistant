import os
import json
from datetime import datetime
from typing import Optional, List, Dict, Any
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import hashlib


class ExportService:
    @staticmethod
    def generate_filename(prefix: str, extension: str = 'docx') -> str:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        return f"{prefix}_{timestamp}.{extension}"

    @staticmethod
    def create_lesson_docx(data: Dict[str, Any], output_path: str) -> str:
        doc = Document()
        
        title = doc.add_heading(data.get('lesson_name', '教案'), level=1)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        meta_table = doc.add_table(rows=5, cols=2)
        meta_table.style = 'Table Grid'
        
        meta_data = [
            ('学科', data.get('subject', '')),
            ('年级', data.get('grade', '')),
            ('教材版本', data.get('textbook', '')),
            ('章节', data.get('chapter', '')),
            ('课时类型', data.get('lesson_type', ''))
        ]
        
        for i, (key, value) in enumerate(meta_data):
            meta_table.rows[i].cells[0].text = key
            meta_table.rows[i].cells[1].text = value
        
        doc.add_heading('教学目标', level=2)
        objectives = data.get('objectives', {})
        if isinstance(objectives, dict):
            for key, value in objectives.items():
                p = doc.add_paragraph()
                p.add_run(f"{key}: ").bold = True
                p.add_run(str(value))
        
        doc.add_heading('重点难点', level=2)
        
        doc.add_paragraph('重点:')
        key_points = data.get('key_points', [])
        for point in key_points:
            doc.add_paragraph(str(point), style='List Bullet')
        
        doc.add_paragraph('难点:')
        difficult_points = data.get('difficult_points', [])
        for point in difficult_points:
            doc.add_paragraph(str(point), style='List Bullet')
        
        doc.add_heading('教学过程', level=2)
        process = data.get('process', {})
        if isinstance(process, dict):
            for stage, content in process.items():
                doc.add_heading(stage, level=3)
                doc.add_paragraph(str(content))
        
        blackboard = data.get('blackboard', '')
        if blackboard:
            doc.add_heading('板书设计', level=2)
            doc.add_paragraph(blackboard)
        
        doc.save(output_path)
        return output_path

    @staticmethod
    def create_exercise_docx(data: Dict[str, Any], output_path: str) -> str:
        doc = Document()
        
        title = doc.add_heading(f"{data.get('subject', '')} - {data.get('knowledge', '')} 练习题", level=1)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        info_para = doc.add_paragraph()
        info_para.add_run(f"年级: {data.get('grade', '')}  |  难度: {data.get('difficulty', '')}  |  题数: {data.get('question_count', 0)}")
        info_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        questions = data.get('questions', [])
        for i, q in enumerate(questions, 1):
            doc.add_heading(f"第{i}题", level=3)
            doc.add_paragraph(f"题目: {q.get('question', '')}")
            
            options = q.get('options', [])
            if options:
                for j, opt in enumerate(options):
                    doc.add_paragraph(f"  {chr(65+j)}. {opt}", style='List Bullet')
            
            answer_text = f"\n答案: {q.get('answer', '')}"
            doc.add_paragraph(answer_text)
            
            explanation = q.get('explanation', '')
            if explanation:
                doc.add_paragraph(f"解析: {explanation}")
            
            doc.add_paragraph()
        
        doc.save(output_path)
        return output_path

    @staticmethod
    def create_lesson_pdf(
        data: Dict[str, Any], 
        output_path: str,
        watermark: Optional[str] = None,
        password: Optional[str] = None
    ) -> str:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.lib.units import inch
        
        try:
            pdfmetrics.registerFont(TTFont('SimSun', 'simsun.ttc'))
            chinese_font = 'SimSun'
        except:
            chinese_font = 'Helvetica'
        
        story = []
        styles = getSampleStyleSheet()
        
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            alignment=1,
            spaceAfter=20,
            fontName=chinese_font
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            spaceBefore=15,
            spaceAfter=10,
            fontName=chinese_font
        )
        
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontSize=10,
            spaceBefore=5,
            spaceAfter=5,
            fontName=chinese_font
        )
        
        story.append(Paragraph(data.get('lesson_name', '教案'), title_style))
        
        meta_data = [
            ['学科', data.get('subject', '')],
            ['年级', data.get('grade', '')],
            ['教材版本', data.get('textbook', '')],
            ['章节', data.get('chapter', '')],
            ['课时类型', data.get('lesson_type', '')]
        ]
        
        meta_table = Table(meta_data, colWidths=[1.5*inch, 4*inch])
        meta_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('FONTNAME', (0, 0), (-1, -1), chinese_font),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ALIGN', (0, 0), (0, -1), 'CENTER'),
        ]))
        story.append(meta_table)
        story.append(Spacer(1, 0.2*inch))
        
        story.append(Paragraph('教学目标', heading_style))
        objectives = data.get('objectives', {})
        if isinstance(objectives, dict):
            for key, value in objectives.items():
                if isinstance(value, list):
                    value = '；'.join(value)
                story.append(Paragraph(f"<b>{key}:</b> {value}", normal_style))
        story.append(Spacer(1, 0.1*inch))
        
        story.append(Paragraph('重点难点', heading_style))
        key_points = data.get('key_points', [])
        if key_points:
            story.append(Paragraph(f"<b>重点:</b> {'；'.join(key_points) if isinstance(key_points, list) else key_points}", normal_style))
        
        difficult_points = data.get('difficult_points', [])
        if difficult_points:
            story.append(Paragraph(f"<b>难点:</b> {'；'.join(difficult_points) if isinstance(difficult_points, list) else difficult_points}", normal_style))
        story.append(Spacer(1, 0.1*inch))
        
        story.append(Paragraph('教学过程', heading_style))
        process = data.get('process', {})
        if isinstance(process, dict):
            process_order = ['intro', 'newContent', 'practice', 'summary', 'homework']
            process_names = {'intro': '导入', 'newContent': '新授', 'practice': '练习', 'summary': '总结', 'homework': '作业'}
            for key in process_order:
                if key in process:
                    value = process[key]
                    if isinstance(value, list):
                        value = '；'.join(value)
                    story.append(Paragraph(f"<b>{process_names.get(key, key)}:</b> {value}", normal_style))
                    story.append(Spacer(1, 0.05*inch))
        story.append(Spacer(1, 0.1*inch))
        
        blackboard = data.get('blackboard', '')
        if blackboard:
            story.append(Paragraph('板书设计', heading_style))
            if isinstance(blackboard, list):
                blackboard = '；'.join(blackboard)
            story.append(Paragraph(blackboard, normal_style))
        
        doc = SimpleDocTemplate(
            output_path,
            pagesize=A4,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )
        
        doc.build(
            story,
            onFirstPage=lambda canvas, doc: ExportService._add_watermark(canvas, doc, watermark) if watermark else None,
            onLaterPages=lambda canvas, doc: ExportService._add_watermark(canvas, doc, watermark) if watermark else None
        )
        
        if password:
            try:
                from PyPDF2 import PdfReader, PdfWriter
                reader = PdfReader(output_path)
                writer = PdfWriter()
                writer.encrypt(password)
                for page in reader.pages:
                    writer.add_page(page)
                with open(output_path, 'wb') as f:
                    writer.write(f)
            except Exception as e:
                print(f"PDF加密失败: {e}")
        
        return output_path
    
    @staticmethod
    def _add_watermark(canvas, doc, watermark):
        from reportlab.pdfgen import canvas as pdf_canvas
        from reportlab.lib.colors import Color
        
        canvas.saveState()
        canvas.setFont('Helvetica', 50)
        canvas.setFillColor(Color(0.7, 0.7, 0.7, alpha=0.3))
        canvas.translate(300, 400)
        canvas.rotate(45)
        canvas.drawCentredString(0, 0, watermark)
        canvas.restoreState()

    @staticmethod
    def create_scorm_package(
        lesson_data: Dict[str, Any],
        package_id: str,
        title: str,
        description: str,
        output_dir: str
    ) -> str:
        import zipfile
        import xml.etree.ElementTree as ET
        
        output_path = os.path.join(output_dir, f"{package_id}.zip")
        
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            manifest_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="{package_id}" version="1.0"
    xmlns="http://www.imsproject.org/xsd/imscp_rootv1p1p2"
    xmlns:adlcp="http://www.adlnet.org/xsd/adlcp_rootv1p2"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
    <metadata>
        <schema>ADL SCORM</schema>
        <schemaversion>1.2</schemaversion>
    </metadata>
    <organizations default="org_1">
        <organization identifier="org_1">
            <title>{title}</title>
            <item identifier="item_1" identifierref="resource_1">
                <title>{title}</title>
            </item>
        </organization>
    </organizations>
    <resources>
        <resource identifier="resource_1" type="webcontent" adlcp:scormtype="sco" href="index.html">
            <file href="index.html"/>
            <file href="scorm.js"/>
        </resource>
    </resources>
</manifest>'''.format(package_id=package_id, title=title)
            
            zipf.writestr('imsmanifest.xml', manifest_xml)
            
            objectives = lesson_data.get('objectives', {})
            key_points = lesson_data.get('key_points', [])
            difficult_points = lesson_data.get('difficult_points', [])
            process = lesson_data.get('process', {})
            blackboard = lesson_data.get('blackboard', '')
            
            def format_list(items):
                if isinstance(items, list):
                    return ''.join([f'<li>{item}</li>' for item in items])
                return f'<li>{items}</li>'
            
            objectives_html = ''
            if isinstance(objectives, dict):
                for key, value in objectives.items():
                    if isinstance(value, list):
                        value = '<ul>' + ''.join([f'<li>{v}</li>' for v in value]) + '</ul>'
                    objectives_html += f'<h3>{key}</h3><p>{value}</p>'
            
            process_html = ''
            if isinstance(process, dict):
                process_order = ['intro', 'newContent', 'practice', 'summary', 'homework']
                process_names = {'intro': '导入环节', 'newContent': '新授环节', 'practice': '练习环节', 'summary': '总结环节', 'homework': '作业环节'}
                for key in process_order:
                    if key in process:
                        value = process[key]
                        if isinstance(value, list):
                            value = '<ul>' + ''.join([f'<li>{v}</li>' for v in value]) + '</ul>'
                        process_html += f'<div class="process-step"><h3>{process_names.get(key, key)}</h3><p>{value}</p></div>'
            
            index_html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <script src="scorm.js"></script>
    <style>
        body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
        h1 {{ color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }}
        h2 {{ color: #34495e; margin-top: 30px; }}
        h3 {{ color: #7f8c8d; }}
        ul {{ padding-left: 20px; }}
        li {{ margin: 10px 0; line-height: 1.6; }}
        .meta {{ background: #ecf0f1; padding: 15px; border-radius: 5px; margin-bottom: 20px; }}
        .meta-item {{ display: inline-block; margin-right: 20px; }}
        .process-step {{ background: #f8f9fa; padding: 15px; margin: 10px 0; border-left: 4px solid #3498db; }}
        .blackboard {{ background: #2c3e50; color: white; padding: 20px; border-radius: 5px; margin-top: 20px; }}
    </style>
</head>
<body>
    <h1>{title}</h1>
    
    <div class="meta">
        <span class="meta-item"><strong>学科：</strong>{subject}</span>
        <span class="meta-item"><strong>年级：</strong>{grade}</span>
    </div>
    
    <h2>教学目标</h2>
    {objectives_html}
    
    <h2>重点难点</h2>
    <h3>重点</h3>
    <ul>{key_points}</ul>
    <h3>难点</h3>
    <ul>{difficult_points}</ul>
    
    <h2>教学过程</h2>
    {process_html}
    
    <h2>板书设计</h2>
    <div class="blackboard">{blackboard}</div>
    
    <script>
        window.onload = function() {{
            if (typeof API != 'undefined') {{
                API.LMSInitialize("");
                API.LMSSetValue("cmi.core.lesson_status", "completed");
                API.LMSCommit("");
            }}
        }};
    </script>
</body>
</html>'''.format(
                title=title,
                subject=lesson_data.get('subject', ''),
                grade=lesson_data.get('grade', ''),
                objectives_html=objectives_html,
                key_points=format_list(key_points),
                difficult_points=format_list(difficult_points),
                process_html=process_html,
                blackboard=blackboard or '暂无'
            )
            
            zipf.writestr('index.html', index_html)
            
            scorm_js = '''var API = null;

function findAPI(win) {
    var findAttempts = 0;
    while ((win.API == null) && (win.parent != null) && (win.parent != win)) {
        findAttempts++;
        if (findAttempts > 500) return null;
        win = win.parent;
    }
    return win.API;
}

function getAPI() {
    if (API == null) {
        API = findAPI(window);
        if (API == null && window.opener != null) {
            API = findAPI(window.opener);
        }
    }
    return API;
}

var ScormAPI = {
    initialize: function() {
        var api = getAPI();
        if (api) {
            return api.LMSInitialize("");
        }
        return "true";
    },
    
    setValue: function(element, value) {
        var api = getAPI();
        if (api) {
            return api.LMSSetValue(element, value);
        }
        return "true";
    },
    
    commit: function() {
        var api = getAPI();
        if (api) {
            return api.LMSCommit("");
        }
        return "true";
    },
    
    finish: function() {
        var api = getAPI();
        if (api) {
            return api.LMSFinish("");
        }
        return "true";
    },
    
    getLastError: function() {
        var api = getAPI();
        if (api) {
            return api.LMSGetLastError();
        }
        return "0";
    },
    
    getErrorString: function(errorCode) {
        var api = getAPI();
        if (api) {
            return api.LMSGetErrorString(errorCode);
        }
        return "No Error";
    }
};

if (typeof window != 'undefined') {
    window.ScormAPI = ScormAPI;
}
'''
            zipf.writestr('scorm.js', scorm_js)
        
        return output_path

    @staticmethod
    def create_homework_report_docx(data: Dict[str, Any], output_path: str) -> str:
        doc = Document()
        
        title = doc.add_heading('作业批改报告', level=1)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        score = data.get('score', 0)
        full_score = data.get('full_score', 100)
        percentage = (score / full_score * 100) if full_score > 0 else 0
        
        score_table = doc.add_table(rows=4, cols=2)
        score_table.style = 'Table Grid'
        
        score_data = [
            ('学科', data.get('subject', '')),
            ('学生姓名', data.get('student_name', '')),
            ('得分', f"{score} / {full_score} ({percentage:.1f}%)"),
            ('批改时间', data.get('created_at', ''))
        ]
        
        for i, (key, value) in enumerate(score_data):
            score_table.rows[i].cells[0].text = key
            score_table.rows[i].cells[1].text = str(value)
        
        doc.add_heading('题目详情', level=2)
        
        questions = data.get('questions', [])
        for i, q in enumerate(questions, 1):
            doc.add_heading(f"第{i}题", level=3)
            
            table = doc.add_table(rows=4, cols=2)
            table.style = 'Table Grid'
            
            table.rows[0].cells[0].text = '学生答案'
            table.rows[0].cells[1].text = q.get('student_answer', '')
            
            table.rows[1].cells[0].text = '正确答案'
            table.rows[1].cells[1].text = q.get('correct_answer', '')
            
            table.rows[2].cells[0].text = '得分'
            table.rows[2].cells[1].text = f"{q.get('score', 0)} / {q.get('max_score', 0)}"
            
            is_correct = q.get('is_correct', False)
            table.rows[3].cells[0].text = '是否正确'
            table.rows[3].cells[1].text = '✓ 正确' if is_correct else '✗ 错误'
            
            analysis = q.get('analysis', '')
            if analysis:
                doc.add_paragraph(f"解析: {analysis}")
            
            doc.add_paragraph()
        
        suggestions = data.get('suggestions', '')
        if suggestions:
            doc.add_heading('教师建议', level=2)
            doc.add_paragraph(suggestions)
        
        doc.save(output_path)
        return output_path


export_service = ExportService()
