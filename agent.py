# legal_agent.py
# Copyright 2025 Google LLC
# Legal Assistant Agent for Startups

from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from google.adk.tools.agent_tool import AgentTool
from .util import load_instruction_from_file

# --- Sub Agent 1: Contract Reviewer ---
contract_reviewer_agent = LlmAgent(
    name="ContractReviewer",
    model="gemini-2.0-flash-001",
    instruction=load_instruction_from_file("contract_reviewer_instruction.txt"),
    tools=[google_search],
    output_key="contract_analysis",
)

# --- Sub Agent 2: Compliance Checker ---
compliance_checker_agent = LlmAgent(
    name="ComplianceChecker",
    model="gemini-2.0-flash-001",
    instruction=load_instruction_from_file("compliance_checker_instruction.txt"),
    tools=[google_search],
    output_key="compliance_report",
)

# --- Sub Agent 3: Document Generator ---
document_generator_agent = LlmAgent(
    name="DocumentGenerator",
    model="gemini-2.0-flash-001",
    instruction=load_instruction_from_file("document_generator_instruction.txt"),
    tools=[google_search],
    output_key="generated_document",
)

# --- Sub Agent 4: Risk Assessor ---
risk_assessor_agent = LlmAgent(
    name="RiskAssessor",
    model="gemini-2.0-flash-001",
    instruction=load_instruction_from_file("risk_assessor_instruction.txt"),
    tools=[google_search],
    output_key="risk_assessment",
)

# --- Sub Agent 5: IP Advisor ---
ip_advisor_agent = LlmAgent(
    name="IPAdvisor",
    model="gemini-2.0-flash-001",
    instruction=load_instruction_from_file("ip_advisor_instruction.txt"),
    tools=[google_search],
    output_key="ip_guidance",
)

# --- Sub Agent 6: Employment Law Helper ---
employment_law_agent = LlmAgent(
    name="EmploymentLawHelper",
    model="gemini-2.0-flash-001",
    instruction=load_instruction_from_file("employment_law_instruction.txt"),
    tools=[google_search],
    output_key="employment_guidance",
)

# --- Sub Agent 7: Business Compliance Auditor ---
business_auditor_agent = LlmAgent(
    name="BusinessComplianceAuditor",
    model="gemini-2.0-flash-001",
    instruction=load_instruction_from_file("business_auditor_instruction.txt"),
    tools=[google_search],
    output_key="business_audit_report",
)

# --- Sub Agent 8: Report Formatter ---
formatter_agent = LlmAgent(
    name="LegalReportFormatter",
    model="gemini-2.0-flash-001",
    instruction="""
    You format legal analysis into clear, actionable reports for startup founders.

    Format the output with:
    1. **Executive Summary** - Key findings in 2-3 sentences
    2. **Detailed Analysis** - Full breakdown from previous agents
    3. **Action Items** - Specific next steps with priority levels (High/Medium/Low)
    4. **Red Flags** - Critical issues requiring immediate legal counsel
    5. **Resources** - Relevant links, templates, or references

    Always include a disclaimer: "This is AI-assisted legal guidance. Consult a licensed attorney for binding legal advice."
    """,
    output_key="final_legal_report",
)

# --- Main Legal Agent Orchestrator ---
legal_assistant_agent = LlmAgent(
    name="legal_assistant_agent",
    model="gemini-2.0-flash-001",
    instruction=load_instruction_from_file("legal_orchestrator_instruction.txt"),
    description="AI Legal Assistant for startups - handles contracts, compliance, documents, risk assessment, IP, and employment law",
    tools=[
        AgentTool(contract_reviewer_agent),
        AgentTool(compliance_checker_agent),
        AgentTool(document_generator_agent),
        AgentTool(risk_assessor_agent),
        AgentTool(ip_advisor_agent),
        AgentTool(employment_law_agent),
        AgentTool(business_auditor_agent),
        AgentTool(formatter_agent),
    ],
    # output_key="final_legal_report"
)


# --- Root Agent for the Runner ---
root_agent = legal_assistant_agent