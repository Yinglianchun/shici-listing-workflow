"""Run from the repository root with Python 3.10+."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
agents = root / 'AGENTS.md'
entries = [root / 'skills' / name / 'SKILL.md' for name in (
    'listing-material-workflow', 'amazon-new-product-listing',
    'amazon-monthly-keyword-opportunities', 'amazon-ads-word-sea',
    'amazon-ads-review', 'amazon-ads-optimization', 'amazon-ads-funnel',
    'amazon-competitor-targeting')]
routing = agents.read_text(encoding='utf-8')
for path in entries:
    assert path.relative_to(root).as_posix() in routing, path
    assert f'name: {path.parent.name}\n' in path.read_text(encoding='utf-8'), path

pending = [agents, *entries]
seen = set()
count = 0
while pending:
    path = pending.pop()
    if path in seen:
        continue
    seen.add(path)
    for link in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
        name, _, anchor = link.partition('#')
        if '://' in name or (name and not name.endswith('.md')):
            continue
        dest = (path.parent / name).resolve() if name else path
        assert dest.is_file(), (path, link)
        if anchor:
            headings = re.findall(r'^#+ (.+)$', dest.read_text(encoding='utf-8'), re.M)
            slugs = {re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-') for h in headings}
            assert anchor in slugs, (path, link)
        pending.append(dest)
        count += 1
print(f'{len(entries)} skills, {len(seen)} documents, {count} links')

# Check the owner and callers, including routes that remain valid if a link disappears.
listing, new, monthly, sea, review, optimization, funnel, competitor = entries
lifecycle = optimization.parent / 'references/lifecycle.md'
for caller, target in [
    (new, 'listing-material-workflow/references/stages.md'),
    (new, 'listing-material-workflow/references/description.md'),
    (lifecycle, 'amazon-monthly-keyword-opportunities/SKILL.md'),
    (lifecycle, 'amazon-ads-funnel/SKILL.md'),
    (monthly, 'amazon-ads-funnel/SKILL.md'),
    (review, 'amazon-ads-word-sea/SKILL.md#复盘直接补的分流'),
    (optimization, 'amazon-ads-word-sea/SKILL.md#复盘直接补的分流'),
    (optimization, 'listing-material-workflow/references/applicability-and-advertising.md#额外精准否定'),
]:
    assert target in caller.read_text(encoding='utf-8'), (caller, target)
