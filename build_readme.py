"""Build the categorized README from resources.csv; deterministic and offline."""
from collections import Counter
import csv,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
SECTIONS={
'Python & Software Foundations':'Learn the language, testing, Git, environments, APIs and reusable application patterns.',
'Math & Statistics':'Learn probability, linear algebra, optimization and statistics.',
'Machine Learning':'Understand baseline models, feature engineering, evaluation and supervised or unsupervised learning.',
'Deep Learning':'Build neural networks; study training frameworks and architectures.',
'Projects & Courses':'Practice applied AI through worked examples and end-to-end builds.',
'LLM Engineering':'Understand language-model architecture, tokenization, adaptation and request handling.',
'Retrieval & RAG':'Build ingestion, search, ranking and grounded question answering.',
'Agents':'Implement tool use, workflows, state, memory, coordination and human review.',
'MCP':'Learn the Model Context Protocol and build compatible tools.',
'Evaluation':'Measure model quality, runtime behavior, inference and application telemetry.',
'Serving':'Package and optimize model inference across hardware and deployment environments.',
'MLOps':'Create traceable pipelines, experiment tracking, deployments and monitoring.',
'Data Engineering':'Ingest, transform, version and validate datasets and data streams.',
'Security':'Design safeguards for secrets, privacy, dependencies and AI application inputs.',
'Multimodal':'Work with text, images, speech, documents and generative media.',
'Interview & System Design':'Practice programming and distributed-system design; explain your projects.'}
def esc(s):return str(s).replace('|',r'\|').replace('\n',' ')
def n(s):return f'{int(s):,}' if s else '—'
def anchor(c):return re.sub(r'[^a-z0-9 -]','',c.lower()).replace(' ','-')
def render(rows):
 counts=Counter(r['category'] for r in rows);levels=Counter(r['level'] for r in rows)
 date=max((r.get('metadata_checked_utc','') for r in rows),default='') or 'not yet verified'
 measured=sum(bool(r.get('stars_at_check')) and bool(r.get('forks_at_check')) for r in rows)
 lines=['# The AI Foundry','', '![The AI Foundry](banner.svg)','', '**From your first line of code to production AI.**','',
 f'**{len(rows):,} independently curated GitHub repositories · {len(counts)} learning paths · {levels["Beginner"]} beginner · {levels["Intermediate"]} intermediate · {levels["Advanced"]} advanced**','',
 'A practical guide for learning AI engineering by building: programming, mathematics, classical machine learning, neural networks, LLMs, retrieval, agents, multimodal AI, evaluation, deployment and more. Each entry connects you to a real project and explains its learning value.','',
 '## Explore the learning map','',
 '[![Learning network — click to explore](learning-map.svg)](https://asimali004.github.io/the-ai-foundry/)','',
 '**[Launch the interactive resource explorer](https://asimali004.github.io/the-ai-foundry/)** — click any learning path, pan and zoom, search resources, filter by difficulty, and sort by stars or forks.','',
 '## Start here','',
 '- **First steps:** Python & Software Foundations, Math & Statistics.','- **Build models:** Machine Learning, Deep Learning, Projects & Courses.','- **Build AI applications:** LLM Engineering, Retrieval & RAG, Agents, MCP, Multimodal.','- **Ship reliable systems:** Evaluation, Serving, MLOps, Data Engineering, Security.','- **Prepare for interviews:** Interview & System Design.','',
 '## Practical guides','',
 '- [12-week learning roadmap](ROADMAP.md) · [Portfolio projects](PROJECTS.md) · [CSV resource index](resources.csv)','- [Data dictionary](DATA_DICTIONARY.md) · [Maintenance guide](MAINTENANCE.md) · [Changelog](CHANGELOG.md)','',
 '## Learning paths','',
 '| Learning path | Resources | Beginner | Intermediate | Advanced |','|---|---:|---:|---:|---:|']
 for c in SECTIONS:
  g=Counter(r['level'] for r in rows if r['category']==c)
  lines.append(f'| [{c}](#{anchor(c)}) | {counts[c]} | {g["Beginner"]} | {g["Intermediate"]} | {g["Advanced"]} |')
 lines.extend(['','## Contribute','','**Have a project or a better learning resource? Contributions are welcome!** Open an issue or submit a pull request using [CONTRIBUTING.md](CONTRIBUTING.md). Suggest a public, useful repository with an original description and verified metadata.','',
 '## About the metadata','',f'- Stars and forks are real public GitHub metadata for **{measured}/{len(rows)}** entries, checked **{date} UTC**. They are snapshots, not live counters or measures of learning quality.',
 '- Last push is the most recent push timestamp returned by GitHub, shown at month granularity below; exact UTC values, language, and available license identifiers are in the CSV.',
 '- Difficulty is editorial, not an upstream prerequisite. A dash means unavailable, not zero. Check upstream documentation and licenses; public does not mean free or safe to execute.',
 '- The collection was assembled through independent topic-based discovery, verification, deduplication by canonical URL and GitHub repository ID, and original learning descriptions. It is not a copied curated list.',''])
 for c,desc in SECTIONS.items():
  lines.extend(['## '+c,'',desc,'','| # | Repository | Level | ⭐ Stars | Forks | Last push | What you can learn |','|---:|---|---|---:|---:|---|---|'])
  for r in rows:
   if r['category']!=c:continue
   lines.append(f'| {r["number"]} | [{r["repository"]}]({r["url"]}) | {r["level"]} | {n(r.get("stars_at_check"))} | {n(r.get("forks_at_check"))} | {(r.get("last_push_utc") or "—")[:7]} | {esc(r["description"])} |')
  lines.extend(['','[↑ Back to learning paths](#learning-paths)',''])
 return '\n'.join(lines)+'\n'
def read_rows():
 with (ROOT/'resources.csv').open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
if __name__=='__main__':(ROOT/'README.md').write_text(render(read_rows()),encoding='utf-8')
