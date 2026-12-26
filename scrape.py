import csv, datetime, json, os, random, re, subprocess, sys, time
import requests

HANDLES = [l.strip().lstrip('@') for l in open('accounts.txt', encoding='utf8')
           if l.strip() and not l.strip().startswith('#')]
UAS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15',
    'Mozilla/5.0 (X11; Linux x86_64; rv:125.0) Gecko/20100101 Firefox/125.0',
]


def profile(h):
    r = requests.get(f'https://www.tiktok.com/@{h}', timeout=30,
                     headers={'User-Agent': random.choice(UAS), 'Accept-Language': 'fr-FR,fr;q=0.9,en;q=0.8'})
    m = re.search(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', r.text, re.S)
    if not m:
        raise RuntimeError('page sans données (TikTok bloque ou le compte est introuvable)')
    detail = json.loads(m.group(1))['__DEFAULT_SCOPE__']['webapp.user-detail']
    st = detail['userInfo']['stats']
    return {'followers': st['followerCount'], 'likes': st['heartCount'], 'videos': st['videoCount']}


def videos(h, last=int(os.environ.get('VIDEOS_PER_ACCOUNT', '20'))):
    items = []
    try:
        out = subprocess.run(['yt-dlp', '--dump-json', '--skip-download', '--playlist-end', str(last),
                              '--sleep-requests', '1', f'https://www.tiktok.com/@{h}'],
                             capture_output=True, text=True, timeout=900)
        for line in out.stdout.splitlines():
            try:
                e = json.loads(line)
            except Exception:
                continue
            d = str(e.get('upload_date') or '')
            date = f'{d[:4]}-{d[4:6]}-{d[6:8]}' if len(d) == 8 else ''
            items.append({'id': e.get('id'), 'desc': (e.get('description') or e.get('title') or '')[:140],
                          'date': date, 'views': e.get('view_count') or 0, 'likes': e.get('like_count') or 0,
                          'comments': e.get('comment_count') or 0,
                          'shares': e.get('repost_count') or e.get('share_count') or 0,
                          'url': e.get('webpage_url') or ''})
    except Exception:
        pass
    return items


today = datetime.date.today().isoformat()
res, errors = {}, {}
for h in HANDLES:
    for attempt in range(3):
        try:
            s = profile(h)
            s['items'] = videos(h)
            s['views'] = sum(i['views'] for i in s['items']) if s['items'] else None
            res[h] = s
            break
        except Exception as e:
            errors[h] = str(e)[:160]
            time.sleep(4 + attempt * 6)
    else:
        continue
    errors.pop(h, None)
    time.sleep(random.uniform(2, 5))

json.dump({'date': today, 'accounts': res, 'errors': errors}, open('latest.json', 'w', encoding='utf8'),
          ensure_ascii=False, indent=1)

new = not os.path.exists('history.csv')
with open('history.csv', 'a', newline='', encoding='utf8') as f:
    w = csv.writer(f)
    if new:
        w.writerow(['date', 'compte', 'abonnes', 'vues_dernieres_videos', 'likes', 'videos'])
    for h, s in res.items():
        w.writerow([today, h, s['followers'], s['views'], s['likes'], s['videos']])

print(f'{len(res)}/{len(HANDLES)} comptes lus', errors or '')
if HANDLES and not res:
    sys.exit(1)
