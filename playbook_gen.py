import argparse
from jinja2 import Template
import pandas as pd  # For potential data organization
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

playbook_template = Template('''
Incident Response Playbook for {{ threat }}:

1. Identification: Analyze logs for anomalies (e.g., high traffic for DDoS).
2. Containment: Isolate affected systems (NIST SP 800-61: Short-term containment).
3. Eradication: Remove threat (e.g., block IPs).
4. Recovery: Restore and monitor.
5. Lessons Learned: Document for future.

Custom Notes: {{ notes }}
''')

def generate_playbook(threat, notes=""):
    """Generate Markdown playbook."""
    content = playbook_template.render(threat=threat, notes=notes)
    with open('playbook.md', 'w') as f:
        f.write(content)
    print("Markdown playbook generated.")

def generate_pdf(content, output_file='playbook.pdf'):
    """Convert to PDF."""
    c = canvas.Canvas(output_file, pagesize=letter)
    y = 750
    for line in content.split('\n'):
        if line.strip():
            c.drawString(100, y, line[:80])  # Truncate for demo
            y -= 20
    c.save()
    print(f"PDF generated: {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="IR Playbook Generator")
    parser.add_argument("--threat", required=True, help="Threat type (e.g., DDoS)")
    parser.add_argument("--notes", default="", help="Additional notes")
    args = parser.parse_args()
    
    content = playbook_template.render(threat=args.threat, notes=args.notes)
    print(content)
    generate_playbook(args.threat, args.notes)
    generate_pdf(content)