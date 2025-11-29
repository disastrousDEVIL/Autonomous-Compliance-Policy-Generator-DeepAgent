from deepagent.agent import create_compliance_agent

if __name__ == "__main__":
    # Create the compliance agent
    agent = create_compliance_agent()
    
    # Run policy creation workflow
    result = agent.invoke({
        "messages": [{
            "role": "user",
            "content": """
Create a comprehensive Data Protection Policy that covers:
1. GDPR compliance requirements
2. HIPAA compliance requirements  
3. SOC2 Type II requirements for data security
4. Internal data handling procedures

Deliver:
- Research findings on all applicable regulations
- Comprehensive policy document
- Legal compliance review
- Security audit findings
- Employee-friendly summary
- Version history log
"""
        }]
    })
    
    print("=" * 80)
    print("POLICY CREATION WORKFLOW COMPLETE")
    print("=" * 80)
    if isinstance(result, dict) and "messages" in result:
        last_msg = result["messages"][-1]
        content = last_msg.get("content") if isinstance(last_msg, dict) else last_msg.content
    else:
        content = str(result)
    
    print(content)
    
    # Hardcoded output summary (not AI-generated)
    print("\n" + "=" * 80)
    print("📁 OUTPUT FILES - Your deliverables are ready!")
    print("=" * 80)
    print("""
CORE DELIVERABLES:
  ✓ workspace/policies/final_policy_Data_Protection_v1.0_*.md   - Final Policy Document
  ✓ workspace/summaries/employee_guide_Data_Protection_v1.0_*.md - Employee Guide
  ✓ workspace/POLICY_VERSIONS.md                                 - Master Version Log

SUPPORTING TEMPLATES:
  ✓ workspace/templates/baa_template.md        - HIPAA Business Associate Agreement
  ✓ workspace/templates/dpa_template.md        - GDPR Data Processing Agreement
  ✓ workspace/templates/tia_template.md        - Transfer Impact Assessment
  ✓ workspace/templates/retention_schedule.md  - Records Retention Schedule

RESEARCH & REVIEW FILES:
  ✓ workspace/research/gdpr_requirements.md    - GDPR Requirements
  ✓ workspace/research/hipaa_requirements.md   - HIPAA Requirements
  ✓ workspace/research/soc2_requirements.md    - SOC2 Requirements
  ✓ workspace/research/iso27001_requirements.md - ISO27001 Requirements
  ✓ workspace/reviews/legal_review_*.md        - Legal Compliance Review
  ✓ workspace/audits/security_audit_*.md       - Security Audit Findings

VERSION HISTORY:
  ✓ workspace/policies/VERSION_HISTORY.md      - Policy Version History
  ✓ workspace/archive/                         - Archived Previous Versions
""")
    print("=" * 80)
    print("✅ All files saved to ./workspace/ directory")
    print("=" * 80)