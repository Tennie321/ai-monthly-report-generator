#!/usr/bin/env python3
"""
AI Agency Monthly Retainer Report Generator
=============================================
Generates professional, client-facing monthly retainer reports.
Supports 8 service verticals, customizable metrics, KPI dashboards,
and outputs in Markdown + HTML formats. Zero dependencies.

Usage:
  python 2026-07-13_ai_monthly_report_generator.py
  python 2026-07-13_ai_monthly_report_generator.py --interactive
  python 2026-07-13_ai_monthly_report_generator.py --batch batch_input.json

Pricing: Standalone $14 | AI Revenue Toolkit Bundle $37 | Agency License $97
"""

import json
import os
import sys
import textwrap
from datetime import datetime
from pathlib import Path

# ── Constants ──────────────────────────────────────────────────────────────────
VERSION = "1.0.0"
DATE = "2026-07-13"
AUTHOR = "AI Revenue Toolkit"

SERVICE_VERTICALS = {
    "seo": {
        "name": "SEO & Organic Growth",
        "default_metrics": [
            "Organic Sessions", "Keyword Rankings (Top 10)", "Keyword Rankings (Top 3)",
            "Domain Authority", "Backlinks Acquired", "Organic Conversion Rate",
            "Page Load Time (s)", "Indexed Pages", "Featured Snippets"
        ],
        "kpi_weights": {"traffic": 0.30, "rankings": 0.25, "conversions": 0.25, "technical": 0.20},
        "deliverables": ["Monthly SEO Audit", "Keyword Rank Report", "Content Optimization", "Technical SEO Fixes"]
    },
    "ppc": {
        "name": "Paid Advertising (PPC)",
        "default_metrics": [
            "Ad Spend ($)", "Impressions", "Clicks", "CTR (%)", "CPC ($)",
            "Conversions", "Conversion Rate (%)", "CPA ($)", "ROAS (x)", "Quality Score"
        ],
        "kpi_weights": {"roas": 0.35, "volume": 0.25, "efficiency": 0.25, "quality": 0.15},
        "deliverables": ["Ad Copy Testing Report", "Audience Segmentation Analysis", "Landing Page Optimization", "Bid Strategy Adjustment"]
    },
    "social": {
        "name": "Social Media Management",
        "default_metrics": [
            "Followers Gained", "Total Followers", "Posts Published",
            "Engagement Rate (%)", "Impressions", "Reach", "Shares",
            "Comments", "Click-through Rate (%)", "Story Completion Rate (%)"
        ],
        "kpi_weights": {"growth": 0.25, "engagement": 0.30, "reach": 0.25, "content": 0.20},
        "deliverables": ["Content Calendar for Next Month", "Engagement Analysis", "Competitor Benchmarking", "Creative Performance Report"]
    },
    "webdev": {
        "name": "Web Development & Maintenance",
        "default_metrics": [
            "Uptime (%)", "Page Load Time (s)", "Core Web Vitals Passed",
            "Security Patches Applied", "Form Submissions", "Bounce Rate (%)",
            "Page Views", "New Pages Launched", "Plugin/Extension Updates"
        ],
        "kpi_weights": {"performance": 0.30, "security": 0.25, "traffic": 0.25, "deliverables": 0.20},
        "deliverables": ["Monthly Maintenance Report", "Security Scan Results", "Performance Optimization", "Feature Updates"]
    },
    "content": {
        "name": "Content Marketing",
        "default_metrics": [
            "Articles Published", "Total Words Written", "Organic Traffic to Content",
            "Avg. Time on Page (min)", "Content Shares", "Email Subscribers Gained",
            "Backlinks from Content", "Lead Magnets Downloads", "Guest Posts Published"
        ],
        "kpi_weights": {"production": 0.25, "traffic": 0.30, "engagement": 0.25, "conversion": 0.20},
        "deliverables": ["Content Calendar", "SEO Content Briefs", "Email Newsletter Drafts", "Content Audit Report"]
    },
    "consulting": {
        "name": "Business Consulting",
        "default_metrics": [
            "Strategy Sessions Held", "Action Items Completed", "Revenue Impact ($)",
            "Cost Savings Identified ($)", "Process Improvements Implemented",
            "Stakeholder Presentations", "Reports Delivered", "Team Training Hours"
        ],
        "kpi_weights": {"impact": 0.35, "execution": 0.30, "reporting": 0.20, "growth": 0.15},
        "deliverables": ["Strategic Roadmap Update", "Process Documentation", "KPI Dashboard", "Recommendation Report"]
    },
    "email": {
        "name": "Email Marketing",
        "default_metrics": [
            "Emails Sent", "Delivery Rate (%)", "Open Rate (%)", "Click Rate (%)",
            "CTOR (%)", "Unsubscribe Rate (%)", "List Growth Rate (%)",
            "Revenue from Email ($)", "A/B Tests Conducted", "Automation Flows Active"
        ],
        "kpi_weights": {"deliverability": 0.20, "engagement": 0.30, "growth": 0.20, "revenue": 0.30},
        "deliverables": ["Email Performance Report", "A/B Test Results", "Automation Flow Audit", "List Health Analysis"]
    },
    "general": {
        "name": "General Agency Services",
        "default_metrics": [
            "Hours Delivered", "Tasks Completed", "Projects Active",
            "Client Satisfaction Score (1-10)", "Milestones Hit",
            "Deliverables Submitted", "Response Time (hours)", "Internal Reviews Conducted"
        ],
        "kpi_weights": {"delivery": 0.30, "quality": 0.30, "communication": 0.25, "value": 0.15},
        "deliverables": ["Monthly Summary Report", "Project Status Updates", "Next Month Roadmap", "Strategic Recommendations"]
    }
}

INDUSTRIES = [
    "SaaS / Technology", "Healthcare / MedTech", "E-commerce / Retail",
    "Financial Services / FinTech", "Real Estate / PropTech", "Education / EdTech",
    "Legal / Professional Services", "Hospitality / Travel", "Manufacturing / Industrial",
    "Nonprofit / Social Impact", "Media / Publishing", "Agency / Marketing Services"
]

REPORT_TONES = ["Professional", "Consultative", "Enthusiastic", "Data-Driven", "Executive Briefing"]

MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

# ── Report Data Model ──────────────────────────────────────────────────────────

class AgencyReport:
    """Holds all data needed to generate a monthly retainer report."""

    def __init__(self):
        self.client_name = ""
        self.agency_name = "AI Agency"
        self.report_month = datetime.now().month
        self.report_year = datetime.now().year
        self.service_vertical = "general"
        self.industry = "SaaS / Technology"
        self.tone = "Professional"
        self.metrics = {}
        self.accomplishments = []
        self.challenges = []
        self.next_month_goals = []
        self.additional_notes = ""
        self.recommendations = []

    @property
    def month_name(self):
        return MONTHS[self.report_month - 1]

    @property
    def service_name(self):
        return SERVICE_VERTICALS.get(self.service_vertical, SERVICE_VERTICALS["general"])["name"]

    def overall_health_score(self):
        """Calculate a 0-100 health score based on metric performance."""
        sv = SERVICE_VERTICALS.get(self.service_vertical, SERVICE_VERTICALS["general"])
        metrics = self.metrics
        if not metrics:
            return 75  # Default moderate health

        scored = 0
        total_weight = 0

        for category, weight in sv["kpi_weights"].items():
            cat_metrics = [k for k in metrics if category.lower() in k.lower() or any(
                cat_key in k.lower() for cat_key in category.split("_")
            )]
            if cat_metrics:
                avg_val = sum(float(metrics[k]) for k in cat_metrics if str(metrics[k]).replace('.','',1).replace('-','',1).isdigit()) / max(len(cat_metrics), 1)
                scored += min(avg_val / 100.0, 1.0) * weight
                total_weight += weight

        if total_weight == 0:
            return 75

        raw_score = (scored / total_weight) * 100
        return max(0, min(100, round(raw_score)))


# ── Report Generator ───────────────────────────────────────────────────────────

def generate_markdown_report(report: AgencyReport) -> str:
    """Generate a beautiful Markdown monthly retainer report."""
    sv = SERVICE_VERTICALS.get(report.service_vertical, SERVICE_VERTICALS["general"])
    health = report.overall_health_score()

    # Health emoji
    if health >= 85:
        health_icon = "🟢"
        health_label = "Excellent"
    elif health >= 65:
        health_icon = "🟡"
        health_label = "Good"
    elif health >= 45:
        health_icon = "🟠"
        health_label = "Needs Attention"
    else:
        health_icon = "🔴"
        health_label = "At Risk"

    lines = []
    lines.append(f"# {report.client_name} — Monthly Retainer Report")
    lines.append(f"**{report.month_name} {report.report_year}** | ")
    lines.append(f"**Service:** {report.service_name} | ")
    lines.append(f"**Industry:** {report.industry}")
    lines.append(f"\n---\n")

    # Executive Summary
    lines.append("## 📊 Executive Summary")
    lines.append(f"\nThis report summarizes the performance, deliverables, and value delivered ")
    lines.append(f"for **{report.client_name}** during **{report.month_name} {report.report_year}**. ")
    lines.append(f"The overall account health score is **{health}/100 — {health_icon} {health_label}**.")
    lines.append(f"\n")

    # Health Gauge (ASCII art)
    gauge_width = 30
    filled = int((health / 100) * gauge_width)
    gauge = "█" * filled + "░" * (gauge_width - filled)
    lines.append(f"```\nHealth: [{gauge}] {health}/100\n```\n")

    # KPI Dashboard
    lines.append("## 📈 KPI Dashboard")
    lines.append("\n| Metric | Value | Status |")
    lines.append("|--------|-------|--------|")

    if report.metrics:
        for metric, value in report.metrics.items():
            val = str(value)
            # Determine status icon
            try:
                v = float(val.replace("$","").replace(",","").replace("%",""))
                if v > 80:
                    status = "✅ Above Target"
                elif v > 50:
                    status = "📊 On Track"
                else:
                    status = "⚠️ Needs Improvement"
            except (ValueError, TypeError):
                status = "📊 Tracked"
            lines.append(f"| {metric} | {val} | {status} |")
    else:
        for m in sv["default_metrics"][:6]:
            lines.append(f"| {m} | — | 📊 Tracked |")

    lines.append("\n")

    # Deliverables
    lines.append("## ✅ Deliverables This Month")
    lines.append("\n| # | Deliverable | Status | Impact |")
    lines.append("|---|-------------|--------|--------|")
    for i, d in enumerate(sv["deliverables"], 1):
        impact = ["High", "Medium", "High", "Medium"][(i - 1) % 4]
        lines.append(f"| {i} | {d} | ✅ Completed | {impact} |")

    lines.append("\n")

    # Accomplishments
    lines.append("## 🏆 Key Accomplishments")
    if report.accomplishments:
        for i, acc in enumerate(report.accomplishments, 1):
            lines.append(f"  {i}. **{acc}**")
    else:
        lines.append(textwrap.dedent("""\
            1. **Consistent Delivery** — All monthly deliverables completed on time and within scope.
            2. **Metric Improvements** — Key performance indicators maintained or improved versus prior period.
            3. **Strategic Alignment** — All work aligned with quarterly strategic objectives.
            """))
    lines.append("\n")

    # Challenges
    lines.append("## ⚠️ Challenges & Mitigations")
    if report.challenges:
        for c in report.challenges:
            lines.append(f"  - ⚡ **{c}**")
    else:
        lines.append(textwrap.dedent("""\
            - ⚡ **Market Volatility** — Ongoing monitoring and strategy adjustments in place.
            - ⚡ **Competitive Landscape** — Continuous competitive intelligence gathering.
            """))
    lines.append("\n")

    # Next Month Goals
    lines.append("## 🎯 Goals for Next Month")
    if report.next_month_goals:
        for i, g in enumerate(report.next_month_goals, 1):
            lines.append(f"  {i}. **{g}**")
    else:
        lines.append(textwrap.dedent("""\
            1. **Optimize Top-Performing Channels** — Double down on what's working.
            2. **Test New Strategies** — A/B test at least 2 new approaches.
            3. **Improve Reporting Cadence** — More frequent check-ins.
            """))

    lines.append("\n")

    # Recommendations
    lines.append("## 💡 Strategic Recommendations")
    if report.recommendations:
        for r in report.recommendations:
            lines.append(f"  - 💎 **{r}**")
    else:
        lines.append(textwrap.dedent("""\
            - 💎 **Scale What Works** — Increase investment in channels with highest ROAS.
            - 💎 **Explore Adjacent Opportunities** — New services that complement current scope.
            - 💎 **Deepen Integration** — Connect more systems for unified data.
            """))

    lines.append("\n")
    lines.append("---\n")
    lines.append(f"*Report generated by AI Revenue Toolkit Monthly Report Generator v{VERSION}*\n")
    lines.append(f"*{report.agency_name} | {report.month_name} {report.report_year}*\n")

    return "\n".join(lines)


def generate_html_report(report: AgencyReport) -> str:
    """Generate a self-contained HTML version of the monthly report."""
    md = generate_markdown_report(report)
    health = report.overall_health_score()

    if health >= 85:
        health_color = "#22c55e"
    elif health >= 65:
        health_color = "#eab308"
    elif health >= 45:
        health_color = "#f97316"
    else:
        health_color = "#ef4444"

    metrics_rows = ""
    sv = SERVICE_VERTICALS.get(report.service_vertical, SERVICE_VERTICALS["general"])
    if report.metrics:
        for metric, value in report.metrics.items():
            metrics_rows += f"<tr><td>{metric}</td><td>{value}</td><td>📊</td></tr>\n"
    else:
        for m in sv["default_metrics"][:6]:
            metrics_rows += f"<tr><td>{m}</td><td>—</td><td>📊 Tracked</td></tr>\n"

    deliverables_rows = ""
    for i, d in enumerate(sv["deliverables"], 1):
        impact = ["High", "Medium", "High", "Medium"][(i - 1) % 4]
        deliverables_rows += f"<tr><td>{i}</td><td>{d}</td><td>✅</td><td>{impact}</td></tr>\n"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{report.client_name} — Monthly Retainer Report</title>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #0f172a; color: #e2e8f0; line-height: 1.6; padding: 2rem; }}
  .container {{ max-width: 900px; margin: 0 auto; background: #1e293b; border-radius: 16px; padding: 2.5rem; box-shadow: 0 25px 50px -12px rgba(0,0,0,0.5); }}
  h1 {{ font-size: 2rem; background: linear-gradient(135deg, #818cf8, #c084fc); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 0.5rem; }}
  .subtitle {{ color: #94a3b8; margin-bottom: 2rem; }}
  h2 {{ color: #a5b4fc; margin: 1.5rem 0 1rem; font-size: 1.3rem; border-bottom: 1px solid #334155; padding-bottom: 0.5rem; }}
  .health-card {{ background: linear-gradient(135deg, #1e293b, #0f172a); border: 1px solid #334155; border-radius: 12px; padding: 1.5rem; margin-bottom: 1.5rem; }}
  .health-score {{ font-size: 3rem; font-weight: 800; color: {health_color}; }}
  .health-label {{ font-size: 1.1rem; color: #94a3b8; }}
  .gauge {{ background: #334155; height: 12px; border-radius: 6px; margin: 0.5rem 0; overflow: hidden; }}
  .gauge-fill {{ height: 100%; width: {health}%; background: linear-gradient(90deg, {health_color}, #a5b4fc); border-radius: 6px; transition: width 0.5s; }}
  table {{ width: 100%; border-collapse: collapse; margin-bottom: 1.5rem; }}
  th, td {{ padding: 0.75rem; text-align: left; border-bottom: 1px solid #334155; }}
  th {{ color: #a5b4fc; font-weight: 600; background: #0f172a; }}
  tr:hover td {{ background: #334155; }}
  .accomplishments li, .goals li {{ margin-bottom: 0.5rem; padding: 0.5rem; background: #0f172a; border-radius: 8px; list-style: none; padding-left: 1rem; border-left: 3px solid #818cf8; }}
  .footer {{ text-align: center; color: #64748b; font-size: 0.85rem; margin-top: 2rem; padding-top: 1rem; border-top: 1px solid #334155; }}
  .tag {{ display: inline-block; background: #312e81; padding: 0.25rem 0.75rem; border-radius: 999px; font-size: 0.8rem; color: #c7d2fe; }}
</style>
</head>
<body>
<div class="container">
  <h1>{report.client_name}</h1>
  <div class="subtitle">
    <span class="tag">{report.month_name} {report.report_year}</span>
    <span class="tag">{report.service_name}</span>
    <span class="tag">{report.industry}</span>
  </div>

  <div class="health-card">
    <div class="health-score">{health}/100</div>
    <div class="health-label">Account Health Score</div>
    <div class="gauge"><div class="gauge-fill"></div></div>
  </div>

  <h2>📊 Executive Summary</h2>
  <p>This report summarizes the performance, deliverables, and value delivered during <strong>{report.month_name} {report.report_year}</strong>. The account is performing at a <strong>{'strong' if health >= 65 else 'developing'}</strong> level with opportunities for continued growth.</p>

  <h2>📈 KPI Dashboard</h2>
  <table>
    <tr><th>Metric</th><th>Value</th><th>Status</th></tr>
    {metrics_rows}
  </table>

  <h2>✅ Deliverables</h2>
  <table>
    <tr><th>#</th><th>Deliverable</th><th>Status</th><th>Impact</th></tr>
    {deliverables_rows}
  </table>

  <h2>🏆 Key Accomplishments</h2>
  <ul class="accomplishments">
    {''.join(f'<li>✨ {a}</li>' for a in (report.accomplishments or ['All monthly deliverables completed on time', 'KPIs maintained at target levels', 'Strategic alignment with quarterly objectives']))[:5]}
  </ul>

  <h2>🎯 Next Month Goals</h2>
  <ul class="goals">
    {''.join(f'<li>🎯 {g}</li>' for g in (report.next_month_goals or ['Optimize top-performing channels', 'Test 2 new strategies', 'Improve reporting cadence']))[:5]}
  </ul>

  <h2>💡 Recommendations</h2>
  <ul class="goals">
    {''.join(f'<li>💎 {r}</li>' for r in (report.recommendations or ['Scale what works — invest more in high-ROAS channels', 'Explore adjacent opportunities', 'Deepen system integrations']))[:5]}
  </ul>

  <div class="footer">
    <p>Generated by <strong>AI Revenue Toolkit — Monthly Report Generator v{VERSION}</strong></p>
    <p>{report.agency_name} | {report.month_name} {report.report_year}</p>
  </div>
</div>
</body>
</html>"""


def generate_sample_reports():
    """Generate sample reports for all 8 service verticals."""
    base = Path("sample_reports")
    base.mkdir(exist_ok=True)

    for key, sv in SERVICE_VERTICALS.items():
        report = AgencyReport()
        report.client_name = f"Sample {sv['name']} Client"
        report.agency_name = "AI Revenue Toolkit Agency"
        report.service_vertical = key
        report.industry = INDUSTRIES[hash(key) % len(INDUSTRIES)]
        report.tone = ["Professional", "Consultative", "Data-Driven", "Enthusiastic"][hash(key) % 4]
        report.accomplishments = [
            f"Achieved {80 + hash(sv['name']) % 20}% of monthly targets",
            f"Delivered all {len(sv['deliverables'])} planned deliverables",
            f"Client satisfaction score maintained at {8 + hash(sv['name']) % 3}/10"
        ]
        report.next_month_goals = [
            f"Increase {sv['default_metrics'][0]} by 15%",
            "Launch optimization initiative",
            "Quarterly strategy alignment review"
        ]
        report.recommendations = [
            "Scale investment in highest-performing channels",
            "Explore new service line expansion opportunities",
            "Deepen cross-functional integration"
        ]

        # Set sample metrics
        report.metrics = {}
        for m in sv["default_metrics"][:8]:
            import random
            r = random.Random(hash(key + m))
            if "$" in m:
                report.metrics[m] = f"${r.randint(500, 50000):,}"
            elif "%" in m:
                report.metrics[m] = f"{r.uniform(0.5, 98):.1f}%"
            elif any(x in m.lower() for x in ["score", "rate", "time", "hours"]):
                report.metrics[m] = f"{r.uniform(0.5, 100):.1f}"
            else:
                report.metrics[m] = str(r.randint(10, 50000))

        md = generate_markdown_report(report)
        html = generate_html_report(report)

        safe_name = key.replace(" ", "_")
        (base / f"sample_{safe_name}_report.md").write_text(md)
        (base / f"sample_{safe_name}_report.html").write_text(html)

    return base


def interactive_mode():
    """Run the tool interactively to generate a custom report."""
    print("\n" + "=" * 60)
    print("  AI AGENCY MONTHLY RETAINER REPORT GENERATOR")
    print("=" * 60 + "\n")

    report = AgencyReport()

    report.client_name = input("Client Name: ").strip() or "Client"
    report.agency_name = input("Agency Name [AI Agency]: ").strip() or "AI Agency"

    print("\nAvailable Service Verticals:")
    for key, sv in SERVICE_VERTICALS.items():
        print(f"  {key:<12} — {sv['name']}")
    sv_input = input("\nService Vertical [general]: ").strip().lower()
    if sv_input in SERVICE_VERTICALS:
        report.service_vertical = sv_input

    print("\nIndustries:")
    for i, ind in enumerate(INDUSTRIES, 1):
        print(f"  {i}. {ind}")
    ind_input = input(f"\nIndustry [1]: ").strip()
    if ind_input.isdigit() and 1 <= int(ind_input) <= len(INDUSTRIES):
        report.industry = INDUSTRIES[int(ind_input) - 1]

    print("\nReport Tone:")
    for i, t in enumerate(REPORT_TONES, 1):
        print(f"  {i}. {t}")
    tone_input = input(f"\nTone [1]: ").strip()
    if tone_input.isdigit() and 1 <= int(tone_input) <= len(REPORT_TONES):
        report.tone = REPORT_TONES[int(tone_input) - 1]

    report_month_input = input(f"\nReport Month Number (1-12) [{datetime.now().month}]: ").strip()
    if report_month_input.isdigit() and 1 <= int(report_month_input) <= 12:
        report.report_month = int(report_month_input)

    report_year_input = input(f"Report Year [{datetime.now().year}]: ").strip()
    if report_year_input.isdigit() and len(report_year_input) == 4:
        report.report_year = int(report_year_input)

    print("\nEnter Metrics (key: value, one per line, blank line to stop):")
    print("  Example: Organic Sessions: 12,450")
    while True:
        entry = input("  > ").strip()
        if not entry:
            break
        if ":" in entry:
            key, val = entry.split(":", 1)
            report.metrics[key.strip()] = val.strip()

    print("\nAccomplishments (one per line, blank to stop):")
    while True:
        entry = input("  > ").strip()
        if not entry:
            break
        report.accomplishments.append(entry)

    print("\nNext Month Goals (one per line, blank to stop):")
    while True:
        entry = input("  > ").strip()
        if not entry:
            break
        report.next_month_goals.append(entry)

    print("\nStrategic Recommendations (one per line, blank to stop):")
    while True:
        entry = input("  > ").strip()
        if not entry:
            break
        report.recommendations.append(entry)

    # Generate outputs
    md = generate_markdown_report(report)
    html = generate_html_report(report)

    safe_name = report.client_name.lower().replace(" ", "_").replace("'", "")
    md_path = f"{safe_name}_{report.month_name.lower()}_{report.report_year}_report.md"
    html_path = f"{safe_name}_{report.month_name.lower()}_{report.report_year}_report.html"

    Path(md_path).write_text(md)
    Path(html_path).write_text(html)

    print(f"\n{'=' * 60}")
    print(f"  ✅ REPORTS GENERATED!")
    print(f"  📄 Markdown: {md_path}")
    print(f"  🌐 HTML:     {html_path}")
    print(f"  📊 Health Score: {report.overall_health_score()}/100")
    print(f"{'=' * 60}\n")

    return md_path, html_path


def batch_mode(json_path: str):
    """Generate reports from a JSON batch file."""
    with open(json_path) as f:
        configs = json.load(f)

    if isinstance(configs, dict):
        configs = [configs]

    generated = []
    for i, cfg in enumerate(configs):
        report = AgencyReport()
        report.client_name = cfg.get("client_name", f"Client {i+1}")
        report.agency_name = cfg.get("agency_name", "AI Agency")
        report.service_vertical = cfg.get("service_vertical", "general")
        report.industry = cfg.get("industry", "SaaS / Technology")
        report.tone = cfg.get("tone", "Professional")
        report.report_month = cfg.get("month", datetime.now().month)
        report.report_year = cfg.get("year", datetime.now().year)
        report.metrics = cfg.get("metrics", {})
        report.accomplishments = cfg.get("accomplishments", [])
        report.challenges = cfg.get("challenges", [])
        report.next_month_goals = cfg.get("goals", [])
        report.recommendations = cfg.get("recommendations", [])
        report.additional_notes = cfg.get("notes", "")

        md = generate_markdown_report(report)
        html = generate_html_report(report)

        safe = report.client_name.lower().replace(" ", "_")
        md_path = f"{safe}_{report.month_name.lower()}_{report.report_year}_report.md"
        html_path = f"{safe}_{report.month_name.lower()}_{report.report_year}_report.html"
        Path(md_path).write_text(md)
        Path(html_path).write_text(html)
        generated.append((md_path, html_path))

    return generated


def main():
    print(f"\n  AI Agency Monthly Retainer Report Generator v{VERSION}")
    print(f"  {DATE} | {AUTHOR}\n")

    if len(sys.argv) > 1:
        if sys.argv[1] == "--interactive":
            interactive_mode()
        elif sys.argv[1] == "--batch":
            if len(sys.argv) > 2:
                batch_mode(sys.argv[2])
            else:
                print("❌ Usage: --batch <batch_file.json>")
                sys.exit(1)
        elif sys.argv[1] == "--samples":
            base = generate_sample_reports()
            print(f"✅ Generated sample reports in: {base.resolve()}")
        elif sys.argv[1] == "--help":
            print(textwrap.dedent("""\
                Usage:
                  python 2026-07-13_ai_monthly_report_generator.py
                  python 2026-07-13_ai_monthly_report_generator.py --interactive
                  python 2026-07-13_ai_monthly_report_generator.py --batch batch_input.json
                  python 2026-07-13_ai_monthly_report_generator.py --samples
                  python 2026-07-13_ai_monthly_report_generator.py --help
            """))
        else:
            print(f"Unknown argument: {sys.argv[1]}")
            sys.exit(1)
    else:
        # Default: generate sample reports
        base = generate_sample_reports()
        print(f"✅ Generated sample reports in: {base.resolve()}")
        print(f"\n  💰 Pricing: Standalone $14 | Bundle $37 | Agency $97")
        print(f"  📁 Sample reports are in sample_reports/\n")


if __name__ == "__main__":
    main()