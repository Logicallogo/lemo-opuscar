"""Episode numbering for the series.  python episode.py claim <film_dir> "<title>"  → writes <film_dir>/episode.json
with the next free number and logs it in series.json.   python episode.py show  → lists episodes and the next number.
A film that already has episode.json keeps its number (re-running claim is safe)."""
import json, os, sys, datetime
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SJ = f'{HERE}/series.json'
S = json.load(open(SJ))
if sys.argv[1] == 'show':
    for e in S['episodes']: print(f"{e['episode']:02d}/{S['episodes_total']:02d}  {e['title']}  ({e['film']})")
    print('next:', S['next_episode']); sys.exit()
film, title = os.path.abspath(sys.argv[2]), sys.argv[3]; EJ = f'{film}/episode.json'
if os.path.exists(EJ): print(open(EJ).read()); sys.exit()
ep = S['next_episode']; assert ep <= S['episodes_total'], 'all episodes of the series are claimed'
fmt = S['episode_label']['format'].format(ep=ep, total=S['episodes_total'])
json.dump({'episode': ep, 'total': S['episodes_total'], 'label': fmt, 'title': title}, open(EJ, 'w'), indent=1)
S['episodes'].append({'episode': ep, 'title': title, 'film': os.path.basename(film), 'date': datetime.date.today().isoformat()})
S['next_episode'] = ep + 1; json.dump(S, open(SJ, 'w'), indent=1); print(fmt)
