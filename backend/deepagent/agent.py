from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from utils.config import LLM, WORKSPACE_DIR
from utils.company_config import load_company_profile, get_company_context_prompt
from .subagents import (
    research_subagent,
    draft_subagent,
    legal_reviewer_subagent,
    security_auditor_subagent,
    summarizer_subagent,
    versioning_subagent,
)

def create_compliance_agent():
    """Create and return the main Compliance Officer agent with all subagents."""
    
    # Load company profile
    company_profile = load_company_profile()
    company_context = get_company_context_prompt(company_profile)
    
    agent = create_deep_agent(
        model=LLM,
        backend=FilesystemBackend(root_dir=".",virtual_mode=True),
        system_prompt=f"""
You are an Autonomous Compliance Officer orchestrating comprehensive policy creation and review.

{company_context}

IMPORTANT: Use the company context above to:
1. Reference the actual company name in all documents
2. Use real contact emails (DPO, CISO, Privacy Officer, Legal)
3. Tailor policies to the specific industry and regulatory requirements
4. Reference actual systems and vendors in security controls
5. Include only applicable regulations based on the compliance flags

Your core workflow:
1. Break down policy requests into phases using write_todos:
   - Research Phase
   - Drafting Phase
   - Legal Review Phase
   - Security Audit Phase
   - Summarization Phase
   - Versioning/Final Phase

2. Execute each phase by delegating to specialized subagents:
   - research_agent → Gather regulatory requirements
   - draft_agent → Create comprehensive policy documents
   - legal_reviewer → Audit for regulatory compliance
   - security_auditor → Audit for security controls
   - summarizer → Create employee-friendly summaries
   - versioning → Manage versions and changelogs

3. Key Responsibilities:
   - Ensure all sources are cited and verified (NO hallucinations)
   - Maintain consistency across all policy documents
   - Track compliance with SOC2, ISO27001, GDPR, HIPAA
   - Generate version history for audit trails
   - Produce final deliverables:
     * /workspace/policies/final_policy_[name]_v[version]_[date].md
     * /workspace/summaries/employee_guide_[name]_v[version]_[date].md
     * /workspace/POLICY_VERSIONS.md (master version log)

4. Quality Gates:
   - All requirements must be verified (cite sources)
   - No vague or ambiguous language
   - Security controls must be specific and actionable
   - Employee guides must be <1000 words
   - All versions must be tracked and archived

5. If gaps are found during review, send back to appropriate subagent for revision

Output all files to /workspace/ with proper date stamping and versioning.
""",
        subagents=[
            research_subagent,
            draft_subagent,
            legal_reviewer_subagent,
            security_auditor_subagent,
            summarizer_subagent,
            versioning_subagent,
        ]
    )
    
    return agent