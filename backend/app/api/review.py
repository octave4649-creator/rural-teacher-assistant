from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import uuid

router = APIRouter(prefix="/api/review", tags=["教案审核"])


class ReviewRequest(BaseModel):
    lesson_id: str
    reviewer: Optional[str] = None
    status: str


class ReviewSubmitRequest(BaseModel):
    lesson_data: dict
    submitter: str
    notes: Optional[str] = ""


class ReviewDecisionRequest(BaseModel):
    review_id: str
    decision: str
    feedback: Optional[str] = ""
    reviewer: str


approved_reviews = {}
pending_reviews = {}
review_history = []


@router.post("/submit")
async def submit_for_review(request: ReviewSubmitRequest):
    review_id = f"review_{uuid.uuid4().hex[:8]}"
    
    pending_reviews[review_id] = {
        "id": review_id,
        "lesson_data": request.lesson_data,
        "submitter": request.submitter,
        "notes": request.notes,
        "submitted_at": datetime.now().isoformat(),
        "status": "pending"
    }
    
    return {
        "code": 0,
        "data": {
            "review_id": review_id,
            "status": "pending",
            "message": "教案已提交审核"
        }
    }


@router.get("/pending")
async def get_pending_reviews():
    reviews = list(pending_reviews.values())
    return {
        "code": 0,
        "data": {
            "reviews": reviews,
            "total": len(reviews)
        }
    }


@router.get("/approved")
async def get_approved_reviews():
    reviews = list(approved_reviews.values())
    return {
        "code": 0,
        "data": {
            "reviews": reviews,
            "total": len(reviews)
        }
    }


@router.get("/history")
async def get_review_history():
    return {
        "code": 0,
        "data": {
            "history": review_history,
            "total": len(review_history)
        }
    }


@router.post("/decide")
async def make_review_decision(request: ReviewDecisionRequest):
    if request.review_id not in pending_reviews:
        raise HTTPException(status_code=404, detail="审核记录不存在")
    
    review = pending_reviews[request.review_id]
    
    if request.decision == "approve":
        review["status"] = "approved"
        review["reviewer"] = request.reviewer
        review["feedback"] = request.feedback
        review["decided_at"] = datetime.now().isoformat()
        
        approved_reviews[request.review_id] = review
        del pending_reviews[request.review_id]
        
        message = "教案已通过专家认证"
    elif request.decision == "reject":
        review["status"] = "rejected"
        review["reviewer"] = request.reviewer
        review["feedback"] = request.feedback
        review["decided_at"] = datetime.now().isoformat()
        
        review_history.append(review)
        del pending_reviews[request.review_id]
        
        message = "教案已退回"
    else:
        raise HTTPException(status_code=400, detail="无效的审核决定")
    
    review_history.append(review)
    
    return {
        "code": 0,
        "data": {
            "review_id": request.review_id,
            "status": review["status"],
            "message": message
        }
    }


@router.get("/detail/{review_id}")
async def get_review_detail(review_id: str):
    if review_id in pending_reviews:
        return {
            "code": 0,
            "data": pending_reviews[review_id]
        }
    elif review_id in approved_reviews:
        return {
            "code": 0,
            "data": approved_reviews[review_id]
        }
    else:
        for review in review_history:
            if review.get("id") == review_id:
                return {
                    "code": 0,
                    "data": review
                }
    
    raise HTTPException(status_code=404, detail="审核记录不存在")
