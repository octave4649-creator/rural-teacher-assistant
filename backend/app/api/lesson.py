from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import StreamingResponse, JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete as sql_delete
from datetime import datetime
import uuid
import json

from app.core.database import get_db
from app.models.lesson import LessonPlan
from app.schemas.lesson import LessonPlanRequest, LessonPlanResponse
from app.services.ai_service import generate_with_ai, get_qianfan_service

router = APIRouter(prefix="/api/lesson", tags=["教案管理"])


LESSON_TEMPLATES = {
    "new": {
        "name": "新授课",
        "description": "适用于新知识点的讲授",
        "process": ["intro", "newContent", "practice", "summary", "homework"]
    },
    "review": {
        "name": "复习课",
        "description": "适用于知识点的回顾与巩固",
        "process": ["knowledgeRecall", "keyPointsReview", "practice", "summary", "homework"]
    },
    "practice": {
        "name": "练习课",
        "description": "适用于技能训练与巩固",
        "process": ["warmUp", "guidedPractice", "independentPractice", "summary", "homework"]
    },
    "experiment": {
        "name": "实验课",
        "description": "适用于科学实验操作",
        "process": ["preparation", "demonstration", "groupExperiment", "conclusion", "homework"]
    },
    "discussion": {
        "name": "讨论课",
        "description": "适用于主题讨论与探究",
        "process": ["leadIn", "groupDiscussion", "presentation", "summary", "homework"]
    }
}

SUBJECT_TEACHING_GUIDELINES = {
    "chinese": {
        "keywords": ["阅读理解", "写作手法", "修辞手法", "课文分析", "字词学习", "朗读", "背诵", "表达"],
        "focus": ["语言文字运用", "思维能力", "审美鉴赏", "文化传承"],
        "methods": ["朗读法", "讲授法", "讨论法", "阅读指导法"]
    },
    "math": {
        "keywords": ["概念讲解", "定理证明", "例题分析", "解题技巧", "公式推导", "计算训练", "思维培养"],
        "focus": ["数学抽象", "逻辑推理", "数学建模", "直观想象", "数学运算", "数据分析"],
        "methods": ["讲授法", "练习法", "启发式教学", "探究式学习", "变式训练"]
    },
    "english": {
        "keywords": ["词汇学习", "语法讲解", "阅读理解", "听力训练", "口语表达", "写作训练"],
        "focus": ["语言能力", "学习能力", "思维品质", "文化品格"],
        "methods": ["交际法", "任务型教学", "情境教学法", "全身反应法"]
    },
    "physics": {
        "keywords": ["概念理解", "原理分析", "实验演示", "公式应用", "计算训练", "问题分析"],
        "focus": ["物理观念", "科学思维", "实验探究", "科学态度与责任"],
        "methods": ["讲授法", "演示实验", "探究式学习", "讨论法"]
    },
    "chemistry": {
        "keywords": ["概念理解", "化学反应", "实验操作", "物质性质", "计算应用", "实验探究"],
        "focus": ["宏观辨识", "微观探析", "符号表征", "变化观念", "平衡思想"],
        "methods": ["讲授法", "实验探究", "多媒体演示", "讨论法"]
    },
    "history": {
        "keywords": ["历史事件", "历史人物", "历史背景", "历史意义", "史料分析", "时空观念"],
        "focus": ["唯物史观", "时空观念", "史料实证", "历史解释", "家国情怀"],
        "methods": ["讲授法", "史料教学", "讨论法", "角色扮演"]
    },
    "politics": {
        "keywords": ["概念理解", "理论分析", "案例分析", "时事政治", "价值判断", "行为指导"],
        "focus": ["政治认同", "理性精神", "法治意识", "公共参与"],
        "methods": ["讲授法", "案例教学", "讨论法", "情境教学"]
    },
    "geography": {
        "keywords": ["区域认知", "人地协调", "地图判读", "地理现象", "地理原理", "空间分布"],
        "focus": ["综合思维", "区域认知", "地理实践力", "人地协调观"],
        "methods": ["讲授法", "地图分析法", "案例教学", "实地考察"]
    },
    "biology": {
        "keywords": ["概念理解", "生命现象", "实验观察", "结构功能", "生理过程", "生态系统"],
        "focus": ["生命观念", "理性思维", "实验探究", "社会责任"],
        "methods": ["讲授法", "观察法", "实验法", "探究法"]
    }
}

GRADE_COGNITIVE_LEVELS = {
    "一年级": {"cognitive": "具体运算阶段", "attention": "15分钟", "teaching_pace": "缓慢", "content_depth": "具体直观"},
    "二年级": {"cognitive": "具体运算阶段", "attention": "15分钟", "teaching_pace": "缓慢", "content_depth": "具体直观"},
    "三年级": {"cognitive": "具体运算阶段向具体运算阶段过渡", "attention": "20分钟", "teaching_pace": "适中", "content_depth": "具体为主，适当抽象"},
    "四年级": {"cognitive": "具体运算阶段向具体运算阶段过渡", "attention": "20分钟", "teaching_pace": "适中", "content_depth": "具体为主，适当抽象"},
    "五年级": {"cognitive": "具体运算阶段", "attention": "20分钟", "teaching_pace": "适中", "content_depth": "具体与抽象结合"},
    "六年级": {"cognitive": "形式运算阶段过渡", "attention": "25分钟", "teaching_pace": "适中", "content_depth": "具体与抽象结合"},
    "七年级": {"cognitive": "形式运算阶段初期", "attention": "25分钟", "teaching_pace": "适中", "content_depth": "抽象思维培养"},
    "八年级": {"cognitive": "形式运算阶段发展", "attention": "30分钟", "teaching_pace": "较快", "content_depth": "抽象思维加强"},
    "九年级": {"cognitive": "形式运算阶段成熟", "attention": "30分钟", "teaching_pace": "较快", "content_depth": "系统化抽象思维"},
    "高一": {"cognitive": "形式运算阶段成熟", "attention": "35分钟", "teaching_pace": "较快", "content_depth": "深度抽象思维"},
    "高二": {"cognitive": "形式运算阶段成熟", "attention": "35分钟", "teaching_pace": "较快", "content_depth": "深度抽象思维"},
    "高三": {"cognitive": "形式运算阶段成熟", "attention": "40分钟", "teaching_pace": "高效", "content_depth": "综合应用创新"}
}


async def generate_lesson_plan_ai(subject, grade, textbook, chapter, lesson_name, lesson_type):
    template = LESSON_TEMPLATES.get(lesson_type, LESSON_TEMPLATES["new"])
    subject_guide = SUBJECT_TEACHING_GUIDELINES.get(subject, SUBJECT_TEACHING_GUIDELINES["chinese"])
    grade_guide = GRADE_COGNITIVE_LEVELS.get(grade, GRADE_COGNITIVE_LEVELS["七年级"])
    
    qianfan_service = get_qianfan_service()
    
    search_context = ""
    enable_search = False
    
    if qianfan_service and enable_search:
        try:
            search_query = f"{grade}{subject}《{lesson_name}》教案 教学设计 教学重点 难点"
            search_result = await qianfan_service.search(search_query, top_k=3)
            if search_result and "choices" in search_result:
                search_content = search_result["choices"][0]["message"]["content"]
                search_context = f"\n\n【参考资料】：{search_content[:500]}\n"
        except Exception as e:
            print(f"搜索服务调用失败: {e}")
    
    system_prompt = """你是一位资深教师，擅长编写高质量教案。
请根据提供的信息生成教案，直接返回JSON格式。
教案包含：教学目标、教学重点、教学难点、教学过程、板书设计。
教学过程包含5个环节：导入、新授、练习、小结、作业。
每个环节需包含时间、教师行为、学生行为。
直接返回JSON，不要其他内容。"""

    prompt = f"""请为{grade}{subject}生成教案《{lesson_name}》

要求：
- 教学目标：知识与技能、过程与方法、情感态度与价值观各1-2条
- 教学重点：2-3个
- 教学难点：1-2个
- 教学过程：导入(3分钟)、新授(20分钟)、练习(10分钟)、小结(5分钟)、作业(2分钟)
- 板书设计：标题+结构+重点

返回JSON格式，不要其他内容。"""

    result = await generate_with_ai(prompt, system_prompt)
    
    try:
        parsed = json.loads(result)
        return normalize_lesson_result(parsed)
    except json.JSONDecodeError:
        import re
        json_match = re.search(r'\{[\s\S]*\}', result)
        if json_match:
            try:
                parsed = json.loads(json_match.group())
                return normalize_lesson_result(parsed)
            except:
                pass
        return {
            "objectives": {
                "knowledge": ["掌握本课基本概念和知识点", "理解核心原理和规律"],
                "process": ["通过自主学习和合作探究掌握学习方法", "培养分析和解决问题的能力"],
                "emotion": ["激发学习兴趣", "培养科学态度和探索精神"]
            },
            "key_points": ["本课核心知识点1", "本课核心知识点2"],
            "difficult_points": ["理解难点1", "应用难点2"],
            "process": {
                "intro": "导入环节（约3分钟）：通过情境创设或复习导入",
                "newContent": "新授环节（约20分钟）：教师讲授与学生探究相结合",
                "practice": "练习环节（约10分钟）：随堂练习和巩固",
                "summary": "总结环节（约5分钟）：知识梳理和能力提升",
                "homework": "作业环节：课后巩固和能力迁移"
            },
            "blackboard": "标题\n\n一、核心概念\n二、重点分析\n三、总结归纳",
            "reflection": ["教学目标达成情况", "学生参与度", "需要改进的地方"]
        }


def clean_punctuation(text):
    if isinstance(text, str):
        return text.replace('：', '').replace(':', '').replace('。', '').replace('.', '').replace('，', '').replace(',', '').replace('；', '').replace(';', '').replace('、', '').strip()
    return text

def normalize_lesson_result(parsed):
    if isinstance(parsed, dict):
        if "教案" in parsed:
            parsed = parsed["教案"]
        
        result = {
            "objectives": parsed.get("教学目标", parsed.get("objectives", {})),
            "key_points": parsed.get("教学重点", parsed.get("key_points", [])),
            "difficult_points": parsed.get("教学难点", parsed.get("difficult_points", [])),
            "process": parsed.get("教学过程", parsed.get("process", {})),
            "blackboard": parsed.get("板书设计", parsed.get("blackboard", "")),
            "reflection": parsed.get("教学反思", parsed.get("reflection", []))
        }
        
        if isinstance(result["objectives"], dict):
            if "知识与技能" in result["objectives"]:
                result["objectives"] = {
                    "knowledge": [clean_punctuation(str(x)) for x in result["objectives"].get("知识与技能", [])],
                    "process": [clean_punctuation(str(x)) for x in result["objectives"].get("过程与方法", [])],
                    "emotion": [clean_punctuation(str(x)) for x in result["objectives"].get("情感态度与价值观", [])]
                }
        
        if isinstance(result["key_points"], list):
            result["key_points"] = [clean_punctuation(str(x)) for x in result["key_points"]]
        
        if isinstance(result["difficult_points"], list):
            result["difficult_points"] = [clean_punctuation(str(x)) for x in result["difficult_points"]]
        
        if isinstance(result["reflection"], list):
            result["reflection"] = [clean_punctuation(str(x)) for x in result["reflection"]]
        
        if isinstance(result["process"], list):
            process_dict = {}
            for item in result["process"]:
                if isinstance(item, dict):
                    key = item.get("环节", item.get("stage", ""))
                    if key:
                        time = item.get('时间', '')
                        teacher = item.get('教师行为', '')
                        student = item.get('学生行为', '')
                        parts = []
                        if time:
                            parts.append(time.replace('：', '').replace(':', ''))
                        if teacher:
                            parts.append(teacher.replace('：', '').replace(':', '').replace('。', '').replace('.', ''))
                        if student:
                            parts.append(student.replace('：', '').replace(':', '').replace('。', '').replace('.', ''))
                        
                        if "导入" in key:
                            process_dict["intro"] = ' '.join(parts) if parts else str(item)
                        elif "新授" in key or "讲授" in key:
                            process_dict["newContent"] = ' '.join(parts) if parts else str(item)
                        elif "练习" in key or "训练" in key:
                            process_dict["practice"] = ' '.join(parts) if parts else str(item)
                        elif "小结" in key or "总结" in key:
                            process_dict["summary"] = ' '.join(parts) if parts else str(item)
                        elif "作业" in key:
                            process_dict["homework"] = ' '.join(parts) if parts else str(item)
            if process_dict:
                result["process"] = process_dict
        elif isinstance(result["process"], dict):
            process_dict = {}
            key_map = {
                "导入": "intro", "新授": "newContent", "讲授": "newContent",
                "练习": "practice", "训练": "practice",
                "小结": "summary", "总结": "summary",
                "作业": "homework"
            }
            for k, v in result["process"].items():
                new_key = key_map.get(k, k)
                if isinstance(v, dict):
                    time = v.get('时间', '')
                    teacher = v.get('教师行为', '')
                    student = v.get('学生行为', '')
                    parts = []
                    if time:
                        parts.append(time.replace('：', '').replace(':', ''))
                    if teacher:
                        parts.append(teacher.replace('：', '').replace(':', '').replace('。', '').replace('.', ''))
                    if student:
                        parts.append(student.replace('：', '').replace(':', '').replace('。', '').replace('.', ''))
                    process_dict[new_key] = ' '.join(parts) if parts else str(v)
                else:
                    process_dict[new_key] = str(v).replace('：', '').replace(':', '').replace('。', '').replace('.', '')
            result["process"] = process_dict
        
        return result
    
    return parsed


@router.post("/generate", response_model=dict)
async def generate_lesson_plan(
    request: LessonPlanRequest,
    db: AsyncSession = Depends(get_db)
):
    try:
        ai_result = await generate_lesson_plan_ai(
            subject=request.subject,
            grade=request.grade,
            textbook=request.textbook,
            chapter=request.chapter,
            lesson_name=request.lesson_name,
            lesson_type=request.lesson_type
        )
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"AI生成失败: {str(e)}")

    lesson_id = str(uuid.uuid4())
    lesson_plan = LessonPlan(
        id=lesson_id,
        subject=request.subject,
        grade=request.grade,
        textbook=request.textbook,
        chapter=request.chapter,
        lesson_name=request.lesson_name,
        lesson_type=request.lesson_type,
        objectives=ai_result.get("objectives", {}),
        key_points=ai_result.get("key_points", []),
        difficult_points=ai_result.get("difficult_points", []),
        process=ai_result.get("process", {}),
        blackboard=str(ai_result.get("blackboard", "")),
        created_at=datetime.utcnow()
    )

    db.add(lesson_plan)
    await db.commit()

    result = {
        "id": lesson_id,
        "subject": request.subject,
        "grade": request.grade,
        "textbook": request.textbook,
        "chapter": request.chapter,
        "lesson_name": request.lesson_name,
        "lesson_type": request.lesson_type,
        "objectives": ai_result.get("objectives", {}),
        "key_points": ai_result.get("key_points", []),
        "difficult_points": ai_result.get("difficult_points", []),
        "process": ai_result.get("process", {}),
        "blackboard": ai_result.get("blackboard", ""),
        "created_at": lesson_plan.created_at.isoformat()
    }

    return {
        "code": 0,
        "message": "教案生成成功",
        "data": result
    }


@router.get("/history", response_model=dict)
async def get_lesson_history(
    page: int = 1,
    size: int = 10,
    keyword: str = None,
    subject: str = None,
    grade: str = None,
    start_date: str = None,
    end_date: str = None,
    db: AsyncSession = Depends(get_db)
):
    offset = (page - 1) * size

    from sqlalchemy import and_
    conditions = []
    
    if keyword:
        conditions.append(LessonPlan.lesson_name.ilike(f"%{keyword}%"))
    if subject:
        conditions.append(LessonPlan.subject == subject)
    if grade:
        conditions.append(LessonPlan.grade == grade)
    if start_date:
        conditions.append(LessonPlan.created_at >= start_date)
    if end_date:
        conditions.append(LessonPlan.created_at <= end_date)
    
    where_clause = and_(*conditions) if conditions else True
    
    stmt = select(LessonPlan).where(where_clause).order_by(LessonPlan.created_at.desc()).offset(offset).limit(size)
    result = await db.execute(stmt)
    lessons = result.scalars().all()

    count_stmt = select(LessonPlan).where(where_clause)
    count_result = await db.execute(count_stmt)
    total = len(count_result.scalars().all())

    items = []
    for lesson in lessons:
        items.append({
            "id": lesson.id,
            "subject": lesson.subject,
            "grade": lesson.grade,
            "textbook": lesson.textbook,
            "chapter": lesson.chapter,
            "lesson_name": lesson.lesson_name,
            "lesson_type": lesson.lesson_type,
            "created_at": lesson.created_at.isoformat() if lesson.created_at else None
        })

    return {
        "code": 0,
        "message": "获取成功",
        "data": {
            "items": items,
            "total": total,
            "page": page,
            "size": size
        }
    }


@router.get("/{lesson_id}", response_model=dict)
async def get_lesson_detail(
    lesson_id: str,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(LessonPlan).where(LessonPlan.id == lesson_id))
    lesson = result.scalar_one_or_none()

    if not lesson:
        raise HTTPException(status_code=404, detail="教案不存在")

    return {
        "code": 0,
        "message": "获取成功",
        "data": {
            "id": lesson.id,
            "subject": lesson.subject,
            "grade": lesson.grade,
            "textbook": lesson.textbook,
            "chapter": lesson.chapter,
            "lesson_name": lesson.lesson_name,
            "lesson_type": lesson.lesson_type,
            "objectives": lesson.objectives,
            "key_points": lesson.key_points,
            "difficult_points": lesson.difficult_points,
            "process": lesson.process,
            "blackboard": lesson.blackboard,
            "created_at": lesson.created_at.isoformat() if lesson.created_at else None,
            "updated_at": lesson.updated_at.isoformat() if lesson.updated_at else None
        }
    }


@router.delete("/{lesson_id}")
async def delete_lesson(
    lesson_id: str,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(LessonPlan).where(LessonPlan.id == lesson_id))
    lesson = result.scalar_one_or_none()

    if not lesson:
        raise HTTPException(status_code=404, detail="教案不存在")

    await db.delete(lesson)
    await db.commit()

    return {
        "code": 0,
        "message": "删除成功"
    }


QUALITY_CRITERIA = {
    "educational": {
        "name": "教育性",
        "weight": 0.20,
        "description": "教学内容是否体现学科核心素养，是否有助于学生全面发展",
        "indicators": [
            "教学目标明确且符合课程标准",
            "体现学科核心素养培养",
            "有利于学生知识、能力、情感全面发展"
        ]
    },
    "scientific": {
        "name": "科学性",
        "weight": 0.20,
        "description": "知识内容是否准确无误，概念解释是否清晰正确",
        "indicators": [
            "知识点准确无误",
            "概念定义清晰准确",
            "逻辑推理严密"
        ]
    },
    "applicability": {
        "name": "适用性",
        "weight": 0.20,
        "description": "教学内容和方法是否符合学生认知特点和年龄特征",
        "indicators": [
            "符合学生认知水平",
            "教学方法适合学生特点",
            "教学难度适中"
        ]
    },
    "practicality": {
        "name": "实用性",
        "weight": 0.15,
        "description": "教学活动设计是否具有可操作性",
        "indicators": [
            "教学环节完整",
            "活动设计具体可操作",
            "时间分配合理"
        ]
    },
    "innovation": {
        "name": "创新性",
        "weight": 0.10,
        "description": "教学设计是否具有创新性",
        "indicators": [
            "教学方法有创新",
            "活动设计有特色",
            "善于利用现代教育技术"
        ]
    },
    "completeness": {
        "name": "完整性",
        "weight": 0.15,
        "description": "教案结构是否完整，要素是否齐全",
        "indicators": [
            "教案结构完整",
            "包含所有必要要素",
            "格式规范"
        ]
    }
}


@router.post("/evaluate")
async def evaluate_lesson_quality(request: Request):
    try:
        body = await request.json()
        lesson_data = body.get("lesson_data", {})
        
        scores = {}
        total_score = 0
        feedback = []
        
        objectives = lesson_data.get("objectives", {})
        key_points = lesson_data.get("key_points", [])
        difficult_points = lesson_data.get("difficult_points", [])
        process = lesson_data.get("process", {})
        blackboard = lesson_data.get("blackboard", "")
        
        educational_score = 70
        if objectives and isinstance(objectives, dict):
            obj_keys = list(objectives.keys())
            if len(obj_keys) >= 3:
                educational_score += 15
            if any(k in str(objectives) for k in ["素养", "能力", "思维", "品质"]):
                educational_score += 15
        educational_score = min(100, educational_score)
        scores["educational"] = educational_score
        total_score += educational_score * QUALITY_CRITERIA["educational"]["weight"]
        if educational_score >= 85:
            feedback.append("教学目标设计优秀，体现了核心素养培养")
        elif educational_score >= 70:
            feedback.append("教学目标设计合理，建议进一步强化素养导向")
        
        scientific_score = 75
        if key_points and len(key_points) >= 2:
            scientific_score += 10
        if difficult_points and len(difficult_points) >= 1:
            scientific_score += 10
        if len(str(key_points) + str(difficult_points)) > 20:
            scientific_score += 5
        scientific_score = min(100, scientific_score)
        scores["scientific"] = scientific_score
        total_score += scientific_score * QUALITY_CRITERIA["scientific"]["weight"]
        if scientific_score >= 85:
            feedback.append("重难点设置准确合理")
        elif scientific_score >= 70:
            feedback.append("重难点设置基本合理，建议进一步明确")
        
        applicability_score = 75
        if process and len(process) >= 4:
            applicability_score += 15
        if isinstance(process, dict):
            for key, value in process.items():
                if isinstance(value, str) and "分钟" in value:
                    applicability_score += 5
                    break
        applicability_score = min(100, applicability_score)
        scores["applicability"] = applicability_score
        total_score += applicability_score * QUALITY_CRITERIA["applicability"]["weight"]
        if applicability_score >= 85:
            feedback.append("教学过程设计符合学生认知特点")
        elif applicability_score >= 70:
            feedback.append("教学过程设计基本合理，建议优化环节衔接")
        
        practicality_score = 70
        if process and len(process) >= 5:
            practicality_score += 15
        if blackboard and len(blackboard) > 10:
            practicality_score += 15
        practicality_score = min(100, practicality_score)
        scores["practicality"] = practicality_score
        total_score += practicality_score * QUALITY_CRITERIA["practicality"]["weight"]
        if practicality_score >= 85:
            feedback.append("教学活动设计具体可操作")
        elif practicality_score >= 70:
            feedback.append("教学活动设计基本完整，建议增加具体操作步骤")
        
        innovation_score = 65
        if process and isinstance(process, dict):
            process_str = str(process)
            if any(k in process_str for k in ["探究", "讨论", "合作", "展示", "创新"]):
                innovation_score += 20
        innovation_score = min(100, innovation_score)
        scores["innovation"] = innovation_score
        total_score += innovation_score * QUALITY_CRITERIA["innovation"]["weight"]
        if innovation_score >= 85:
            feedback.append("教学设计有创新亮点")
        elif innovation_score >= 70:
            feedback.append("建议增加更多创新性教学活动")
        
        completeness_score = 75
        required_fields = ["objectives", "key_points", "difficult_points", "process", "blackboard"]
        for field in required_fields:
            if lesson_data.get(field):
                completeness_score += 5
        completeness_score = min(100, completeness_score)
        scores["completeness"] = completeness_score
        total_score += completeness_score * QUALITY_CRITERIA["completeness"]["weight"]
        if completeness_score >= 90:
            feedback.append("教案结构完整，要素齐全")
        elif completeness_score >= 75:
            feedback.append("教案结构基本完整，建议补充反思等要素")
        
        overall_score = round(total_score, 1)
        passed = overall_score >= 85
        
        return {
            "code": 0,
            "data": {
                "overall_score": overall_score,
                "passed": passed,
                "grade": "优秀" if overall_score >= 90 else "良好" if overall_score >= 85 else "合格" if overall_score >= 70 else "待改进",
                "scores": scores,
                "criteria": QUALITY_CRITERIA,
                "feedback": feedback,
                "suggestions": [
                    "建议根据学生实际情况调整教学难度",
                    "可适当增加互动环节，提高学生参与度",
                    "注意把握教学节奏，确保重点内容讲解充分"
                ] if overall_score < 90 else []
            }
        }
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JSONResponse(
            status_code=500,
            content={"code": 1, "message": f"评估失败: {str(e)}"}
        )
