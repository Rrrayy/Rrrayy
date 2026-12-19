from pathlib import Path  # Locate assets.
import json,os,urllib.request  # Retrieve public contribution counts.
def draw(weeks,dark):  # Build a seven-row track with an original pixel fox.
	bg,wall,ink,colors=('#0d1117','#343e63','#eef3ff',['#33405a','#377a83','#40ad9e','#78e5bc','#e0ff70']) if dark else ('#f6f8fc','#d1d9ec','#202e45',['#cbd4e5','#9bded1','#59c2b1','#188d83','#00554b'])  # Theme.
	points=[]  # Travel order.
	for row in range(7):  # Keep weekdays aligned.
		for col in (range(53) if row%2==0 else reversed(range(53))):  # Alternate direction.
			points.append((26+col*18,24+row*24,col,row))  # Track coordinates.
	svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 988 192" width="988" height="192" role="img" aria-label="Pac-Man contribution maze · {"GitHub contributions" if weeks else "arcade preview"}"><rect width="988" height="192" fill="{bg}" rx="15"/>']  # Canvas.
	svg.append(f'<rect x="7" y="6" width="974" height="180" rx="12" fill="none" stroke="{wall}" stroke-width="3"/>')  # Border.
	for row in range(6):  # Open opposite ends of the corridors.
		svg.append(f'<path d="M{8 if row%2==0 else 43} {36+24*row}h937" stroke="{wall}" stroke-linecap="round" stroke-width="4"/>')  # Walls.
	for index,(x,y,col,row) in enumerate(points):  # Light each contribution.
		count=weeks[col].get(row,-1) if weeks and col<len(weeks) else (-1 if weeks else (col*7+row*3)%11)  # Decorative fallback for local preview.
		if count<0:continue  # Skip future days.
		level=sum(count>=limit for limit in (1,3,6,10))  # Scale activity.
		start=(index+1)/380  # Sync collection to motion.
		svg.append(f'<circle cx="{x}" cy="{y}" r="{2+level*.7}" fill="{colors[level]}"><animate attributeName="opacity" dur="28s" repeatCount="indefinite" calcMode="discrete" values="1;0;1;1" keyTimes="0;{start:.6f};0.99;1"/></circle>')  # Respawn after loop.
	route='M'+ ' L'.join(f'{x} {y}' for x,y,_,_ in points)  # Path follows the entire calendar.
	svg.append(f'<g><animateMotion path="{route}" dur="28s" repeatCount="indefinite" keyPoints="0;0;1;1" keyTimes="0;0.00263;0.97632;1" calcMode="linear"/><g><path d="M0 0L16 -11A19 19 0 1 0 16 11Z" fill="#ffe14b"/><animateTransform attributeName="transform" type="rotate" values="0;7;0" dur=".32s" repeatCount="indefinite"/></g></g></svg>')  # Original arcade mouth animation.
	return ''.join(svg)  # Self-contained SVG.
if __name__=='__main__':  # Render from the profile root.
	weeks=[]  # Local preview is decorative.
	if os.getenv('GH_TOKEN'):  # Actions supplies an ephemeral token.
		query='{user(login:"Rrrayy"){contributionsCollection{contributionCalendar{weeks{contributionDays{weekday contributionCount}}}}}}'  # Public calendar.
		request=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})  # Authenticated query.
		with urllib.request.urlopen(request,timeout=20) as response:  # Fail before replacing existing assets.
			rows=json.load(response)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']  # Parse weeks.
		weeks=[{day['weekday']:day['contributionCount'] for day in week['contributionDays']} for week in rows[-53:]]  # Keep 53 weeks.
		if not weeks:raise ValueError('Empty calendar')  # Prevent a misleading blank refresh.
	for theme in ('light','dark'):  # Publish theme variants.
		Path('assets/maze-'+theme+'.svg').write_text(draw(weeks,theme=='dark'),encoding='utf-8')  # Save SVG.
