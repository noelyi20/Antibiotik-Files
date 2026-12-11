with open('frontend/js/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

target_tab = "if (params.has('tab')) this.consultationTab = params.get('tab');"
replacement_tab = """if (params.has('tab')) {
                            if (this.currentRoute === 'profil') {
                                this.userAuthTab = params.get('tab');
                            } else {
                                this.consultationTab = params.get('tab');
                            }
                        }
                        if (params.has('auth_tab')) this.userAuthTab = params.get('auth_tab');"""

assert target_tab in app_js, 'target_tab not found in app.js'
app_js = app_js.replace(target_tab, replacement_tab)

assert app_js.count('\u2014') == 0, 'Em-dash introduced in app.js!'

with open('frontend/js/app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

with open('backend/public/js/app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print('app.js patched successfully!')

with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Clean up portal_badge whitespace in index.html
old_badge = """                                <span class="text-[11px] font-bold px-2.5 py-1 bg-blue-50 text-[#0055D3] rounded-full border border-blue-200/60" x-text="t('profile.portal_badge')">
                                    Portal Akun Terpadu
                                </span>"""

new_badge = """                                <span class="text-[11px] font-bold px-2.5 py-1 bg-blue-50 text-[#0055D3] rounded-full border border-blue-200/60" x-text="t('profile.portal_badge')"></span>"""

if old_badge in html:
    html = html.replace(old_badge, new_badge)
    print('Cleaned up portal_badge span in index.html')

assert html.count('\u2014') == 0, 'Em-dash in index.html!'

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('index.html patched successfully!')
