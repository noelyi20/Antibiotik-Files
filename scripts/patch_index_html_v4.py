import re

with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update cache busters to v4
html = re.sub(r'js/storage\.js\?v=[^\'"]+', 'js/storage.js?v=20261122_v4', html)
html = re.sub(r'js/i18n\.js\?v=[^\'"]+', 'js/i18n.js?v=20261122_v4', html)
html = re.sub(r'js/api\.js\?v=[^\'"]+', 'js/api.js?v=20261122_v4', html)
html = re.sub(r'js/app\.js\?v=[^\'"]+', 'js/app.js?v=20261122_v4', html)
html = re.sub(r'js/alpine\.min\.js\?v=[^\'"]+', 'js/alpine.min.js?v=20261122_v4', html)

# 2. View 2: Pengertian & Fungsi
# Replace the header of Pengertian
old_pengertian_header = '''            <div class="border-b border-slate-200 pb-6 flex flex-col sm:flex-row sm:items-end justify-between gap-4">
                <div>
                    <div class="inline-flex items-center gap-2 text-xs font-bold text-[#0055D3] bg-blue-50 border border-blue-200/70 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                        <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                        <span>Modul Farmakologi Dasar</span>
                    </div>
                    <h1 class="text-2xl sm:text-4xl font-extrabold text-slate-950 tracking-tight mt-1">Pengertian dan Fungsi Antibiotik</h1>
                    <p class="text-xs sm:text-sm text-slate-600 mt-1">Dasar ilmiah dan mekanisme molekuler antibiotik dalam melumpuhkan infeksi bakteri.</p>
                </div>
                <button @click="navigate('aturan')" class="px-5 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold shrink-0 cursor-pointer transition shadow-xs">
                    Lanjut: Aturan Penggunaan Benar →
                </button>
            </div>'''

new_pengertian_header = '''            <div class="border-b border-slate-200 pb-6 flex flex-col sm:flex-row sm:items-end justify-between gap-4">
                <div>
                    <div class="inline-flex items-center gap-2 text-xs font-bold text-[#0055D3] bg-blue-50 border border-blue-200/70 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                        <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                        <span x-text="t('education_pages.mod1_badge')">Modul Farmakologi Dasar</span>
                    </div>
                    <h1 class="text-2xl sm:text-4xl font-extrabold text-slate-950 tracking-tight mt-1" x-text="t('education_pages.mod1_title')">Pengertian dan Fungsi Antibiotik</h1>
                    <p class="text-xs sm:text-sm text-slate-600 mt-1" x-text="t('education_pages.mod1_desc')">Dasar ilmiah dan mekanisme molekuler antibiotik dalam melumpuhkan infeksi bakteri.</p>
                </div>
                <button @click="navigate('aturan')" class="px-5 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold shrink-0 cursor-pointer transition shadow-xs">
                    <span x-text="t('education_pages.mod1_next')">Lanjut: Aturan Penggunaan Benar →</span>
                </button>
            </div>'''

assert old_pengertian_header in html, 'old_pengertian_header not found'
html = html.replace(old_pengertian_header, new_pengertian_header)

# In Pengertian content grid: make table header and body dynamic
old_pengertian_table = '''                                <thead>
                                    <tr class="bg-slate-50 text-slate-800 border-b border-slate-200 font-bold uppercase tracking-wider">
                                        <th class="p-3">Golongan</th>
                                        <th class="p-3">Sifat Kerja</th>
                                        <th class="p-3">Target / Mekanisme</th>
                                        <th class="p-3">Contoh Molekul Obat</th>
                                    </tr>
                                </thead>
                                <tbody class="divide-y divide-slate-100">
                                    <template x-for="item in antibioticClasses" :key="item.name">
                                        <tr class="hover:bg-slate-50">
                                            <td class="p-3 font-bold text-slate-900" x-text="item.name"></td>
                                            <td class="p-3 font-semibold text-[#0055D3]" x-text="item.type"></td>
                                            <td class="p-3 text-slate-600" x-text="item.mechanism"></td>
                                            <td class="p-3 font-medium text-slate-900" x-text="item.examples"></td>
                                        </tr>
                                    </template>
                                </tbody>'''

new_pengertian_table = '''                                <thead>
                                    <tr class="bg-slate-50 text-slate-800 border-b border-slate-200 font-bold uppercase tracking-wider">
                                        <th class="p-3" x-text="lang === 'en' ? 'Drug Class' : 'Golongan'">Golongan</th>
                                        <th class="p-3" x-text="lang === 'en' ? 'Action Type' : 'Sifat Kerja'">Sifat Kerja</th>
                                        <th class="p-3" x-text="lang === 'en' ? 'Target / Mechanism' : 'Target / Mekanisme'">Target / Mekanisme</th>
                                        <th class="p-3" x-text="lang === 'en' ? 'Example Molecules' : 'Contoh Molekul Obat'">Contoh Molekul Obat</th>
                                    </tr>
                                </thead>
                                <tbody class="divide-y divide-slate-100">
                                    <template x-for="item in antibioticClasses" :key="item.name">
                                        <tr class="hover:bg-slate-50">
                                            <td class="p-3 font-bold text-slate-900" x-text="item.name"></td>
                                            <td class="p-3 font-semibold text-[#0055D3]" x-text="lang === 'en' ? item.type_en : item.type"></td>
                                            <td class="p-3 text-slate-600" x-text="lang === 'en' ? item.mechanism_en : item.mechanism"></td>
                                            <td class="p-3 font-medium text-slate-900" x-text="item.examples"></td>
                                        </tr>
                                    </template>
                                </tbody>'''

assert old_pengertian_table in html, 'old_pengertian_table not found'
html = html.replace(old_pengertian_table, new_pengertian_table)

print('Step 1: Pengertian header and table patched.')

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
