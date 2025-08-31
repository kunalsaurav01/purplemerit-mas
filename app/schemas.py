from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional, Literal, Dict, Any


LeadCategory = Literal["CampaignQualified", "ColdLead", "GeneralInquiry"]


class Lead(BaseModel):
id: str
email: Optional[EmailStr] = None
name: Optional[str] = None
source: Optional[str] = None
message: Optional[str] = None
attributes: Dict[str, Any] = {}


class TriageResult(BaseModel):
lead_id: str
category: LeadCategory
confidence: float = Field(ge=0, le=1)
reasons: List[str] = []


class OutreachPlan(BaseModel):
lead_id: str
channel: Literal["email", "sms", "social"]
template_id: str
variables: Dict[str, Any] = {}


class CampaignMetrics(BaseModel):
campaign_id: str
ctr: float
cvr: float
cpa: float
lift: float


class HandoffEnvelope(BaseModel):
trace_id: str
from_agent: str
to_agent: str
lead: Lead
context: Dict[str, Any] = {}