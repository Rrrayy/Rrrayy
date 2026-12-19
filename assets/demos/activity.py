from pathlib import Path  # Store the SVG beside the README.
from datetime import date,timedelta  # Check that the calendar is consecutive.
import json,subprocess,sys  # Query the public profile with GitHub CLI.
query='{user(login:"Rrrayy"){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'  # Read the calendar.
if len(sys.argv)>1:  # Accept a verified local snapshot.
	rows=json.loads(sys.argv[1])  # Date and count pairs.
else:  # Scheduled refresh.
	raw=subprocess.check_output(['gh','api','graphql','-f','query='+query,'--jq','[.data.user.contributionsCollection.contributionCalendar.weeks[].contributionDays[]|[.date,.contributionCount]][-31:]'])  # Request the latest month.
	rows=json.loads(raw)  # Decode the response.
days=[date.fromisoformat(day) for day,count in rows]  # Parse ISO dates.
counts=[count for day,count in rows]  # Use daily counts.
if len(rows)!=31 or any(day!=days[0]+timedelta(days=index) for index,day in enumerate(days)) or any(type(n)!=int or n<0 for n in counts):  # Reject partial data.
	raise ValueError('Invalid contribution calendar')  # Preserve the last successful image.
scale=max(4,((max(counts)+3)//4)*4)  # Choose four equal intervals.
points=[(56+29*i,197-128*n/scale) for i,n in enumerate(counts)]  # Position daily values.
line='M'+' L'.join(f'{x} {y:.2f}' for x,y in points)  # Keep the actual daily shape.
svg=[f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 970 244" width="970" height="244" role="img">
<title>{days[0]} — {days[-1]} · {sum(counts)} contributions</title>
<style>text{{font:14px Arial,sans-serif;fill:#687489}}.title{{font:bold 19px Arial,sans-serif;fill:#25324a}}.bg{{fill:#f6f8fb}}@media(prefers-color-scheme:dark){{text{{fill:#abb8cb}}.title{{fill:#eef2fa}}.bg{{fill:#101620}}}}</style>
<defs><linearGradient id="wash" x2="0" y2="1"><stop stop-color="#8172ec" stop-opacity=".32"/><stop offset="1" stop-color="#8172ec" stop-opacity=".02"/></linearGradient></defs>
<rect class="bg" width="970" height="244" rx="15"/>
<text class="title" x="30" y="36">{sum(counts)} contributions · 31 days</text>
<text x="930" y="36" text-anchor="end">{days[0]} — {days[-1]}</text>"""]  # Accessible summary.
for index in range(5):  # Label grid lines.
	y=197-32*index  # Align the ticks.
	svg.append(f'<path d="M56 {y}H926" stroke="#8994ad" opacity=".2"/><text x="42" y="{y+5}" text-anchor="end">{index*scale//4}</text>')  # Draw grid.
svg.append(f'<path d="{line}V197H56Z" fill="url(#wash)"/><path d="{line}" fill="none" stroke="#8978ef" stroke-width="3" stroke-linejoin="round"/>')  # Draw the chart.
for index,(x,y) in enumerate(points):  # Mark each observation.
	svg.append(f'<circle cx="{x}" cy="{y:.2f}" r="3.6" fill="#19ac9b"><title>{days[index]} · {counts[index]}</title></circle>')  # Daily value.
	if index%5==0:svg.append(f'<text x="{x}" y="225" text-anchor="middle">{days[index]:%m/%d}</text>')  # Date label.
Path('assets/activity.svg').write_text('\n'.join(svg+['</svg>'])+'\n',encoding='utf8')  # Publish only after validation.
