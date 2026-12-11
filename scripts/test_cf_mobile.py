import urllib.request

url = 'https://detect-vehicle-orientation-description.trycloudflare.com/'
headers = {
    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
}

req = urllib.request.Request(url, headers=headers)
with urllib.request.urlopen(req) as res:
    html = res.read().decode('utf-8')
    print('HTML length:', len(html))
    print("Contains t('home.hero_badge'):", "t('home.hero_badge')" in html)
    print("Contains t('catalog.title'):", "t('catalog.title')" in html)
    print("Contains t('profile.tab_login'):", "t('profile.tab_login')" in html)
