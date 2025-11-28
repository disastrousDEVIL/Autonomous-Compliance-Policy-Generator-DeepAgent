try:
    from backend.deepagent.agent import create_compliance_agent
except ModuleNotFoundError:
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
    print("\n" + "=" * 80)
    print("Generated files in ./workspace/:")
    print("  ✓ research/        - Regulatory requirements")
    print("  ✓ policies/        - Draft and final policies")
    print("  ✓ reviews/         - Legal compliance reviews")
    print("  ✓ audits/          - Security audits")
    print("  ✓ summaries/       - Employee-friendly guides")
    print("  ✓ archive/         - Previous versions")
    print("=" * 80)