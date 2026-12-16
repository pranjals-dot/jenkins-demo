import json
import html

with open("sonar-measures.json") as f:
    measures_data = json.load(f)
with open("sonar-issues.json") as f:
    issues_data = json.load(f)

measures = {m["metric"]: m.get("value", "n/a") for m in measures_data["component"]["measures"]}
issues = issues_data.get("issues", [])

rows = ""
for issue in issues:
    rows += (
        "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>\n".format(
            html.escape(str(issue.get("severity", ""))),
            html.escape(str(issue.get("type", ""))),
            html.escape(str(issue.get("component", "")).split(":")[-1]),
            html.escape(str(issue.get("line", ""))),
            html.escape(str(issue.get("message", ""))),
        )
    )

report = """<h2>SonarQube report: demo-app</h2>
<p><b>Quality gate:</b> {gate}</p>
<ul>
<li>Lines of code: {ncloc}</li>
<li>Coverage: {coverage}%</li>
<li>Bugs: {bugs}</li>
<li>Vulnerabilities: {vulns}</li>
<li>Code smells: {smells}</li>
<li>Duplicated lines: {dup}%</li>
</ul>
<h3>Issues ({count})</h3>
<table border="1" cellpadding="4" cellspacing="0">
<tr><th>Severity</th><th>Type</th><th>File</th><th>Line</th><th>Message</th></tr>
{rows}</table>
""".format(
    gate=measures.get("alert_status", "n/a"),
    ncloc=measures.get("ncloc", "n/a"),
    coverage=measures.get("coverage", "n/a"),
    bugs=measures.get("bugs", "n/a"),
    vulns=measures.get("vulnerabilities", "n/a"),
    smells=measures.get("code_smells", "n/a"),
    dup=measures.get("duplicated_lines_density", "n/a"),
    count=len(issues),
    rows=rows,
)

with open("sonar-report.html", "w") as f:
    f.write(report)
