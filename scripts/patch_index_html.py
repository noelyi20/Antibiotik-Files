import sys

with open('frontend/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Desktop Navbar: Hide Consultation for admin
old_desktop_nav = """                <!-- Konsultasi & Pengaduan (Fitur Pengaduan / Konsultasi Obat) -->
                <a @click.prevent="navigate('konsultasi')" href="#/konsultasi"
                   class="text-xs transition cursor-pointer select-none flex items-center gap-1.5"
                   :class="currentRoute === 'konsultasi' ? 'bg-[#FFD200] text-slate-950 font-bold px-4 py-2 rounded-full shadow-xs' : 'text-slate-800 hover:text-blue-600 font-semibold px-3 py-2'">"""

new_desktop_nav = """                <!-- Konsultasi & Pengaduan (Fitur Pengaduan / Konsultasi Obat) -->
                <a x-show="!adminLoggedIn" @click.prevent="navigate('konsultasi')" href="#/konsultasi"
                   class="text-xs transition cursor-pointer select-none flex items-center gap-1.5"
                   :class="currentRoute === 'konsultasi' ? 'bg-[#FFD200] text-slate-950 font-bold px-4 py-2 rounded-full shadow-xs' : 'text-slate-800 hover:text-blue-600 font-semibold px-3 py-2'">"""

# 2. Mobile Drawer: Hide Consultation for admin
old_mobile_nav = """            <a @click.prevent="navigate('konsultasi')" href="#/konsultasi" class="block px-4 py-2.5 rounded-full text-xs font-bold"
               :class="currentRoute === 'konsultasi' ? 'bg-[#FFD200] text-slate-950' : 'text-slate-800 hover:bg-slate-50'">
                <span x-text="t('nav.consultation')">Konsultasi & Pengaduan</span>
            </a>"""

new_mobile_nav = """            <a x-show="!adminLoggedIn" @click.prevent="navigate('konsultasi')" href="#/konsultasi" class="block px-4 py-2.5 rounded-full text-xs font-bold"
               :class="currentRoute === 'konsultasi' ? 'bg-[#FFD200] text-slate-950' : 'text-slate-800 hover:bg-slate-50'">
                <span x-text="t('nav.consultation')">Konsultasi & Pengaduan</span>
            </a>"""

# 3. Profile View: Hide Consultation Card for admin and bind i18n
old_profile_consultation = """                        <!-- Card Layanan Farmasi & Pengaduan Pasien -->
                        <div class="bg-[#0B1727] text-white p-6 rounded-3xl space-y-4 shadow-sm">
                            <div class="flex items-center justify-between">
                                <div class="flex items-center gap-2">
                                    <span class="w-2 h-2 rounded-full bg-[#FFD200]"></span>
                                    <span class="text-xs font-bold uppercase tracking-wider text-slate-300">Konsultasi Resmi</span>
                                </div>
                                <span x-show="consultationsList.length > 0" class="px-2 py-0.5 rounded-full bg-blue-600 text-white text-[10px] font-bold" x-text="consultationsList.length + ' Konsultasi'"></span>
                            </div>
                            <h3 class="text-base font-bold text-white">Konsultasi & Pengaduan Obat</h3>
                            <p class="text-xs text-slate-300 leading-relaxed">
                                Punya pertanyaan aturan minum, mengalami keluhan efek samping, atau ingin mengadukan mutu sediaan obat? Ajukan tiket konsultasi langsung ke tim apoteker MediLens.
                            </p>
                            <button @click="navigate('konsultasi')" type="button" class="w-full py-2.5 bg-[#FFD200] hover:bg-[#F5B700] text-slate-950 font-bold rounded-full text-xs transition cursor-pointer flex items-center justify-center gap-2">
                                <svg class="w-4 h-4 text-slate-900" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8.625 9.75a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H8.25m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H12m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0h-.375m-13.5 3.01c0 1.6 1.123 2.994 2.707 3.227 1.087.16 2.185.283 3.293.369V21l4.184-4.183a1.14 1.14 0 0 1 .778-.332 48.294 48.294 0 0 0 5.83-.498c1.585-.233 2.708-1.626 2.708-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0 0 12 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v5.019Z"/></svg>
                                <span>Buka Layanan Konsultasi Obat →</span>
                            </button>
                        </div>"""

new_profile_consultation = """                        <!-- Card Layanan Farmasi & Pengaduan Pasien -->
                        <div x-show="!adminLoggedIn" class="bg-[#0B1727] text-white p-6 rounded-3xl space-y-4 shadow-sm">
                            <div class="flex items-center justify-between">
                                <div class="flex items-center gap-2">
                                    <span class="w-2 h-2 rounded-full bg-[#FFD200]"></span>
                                    <span class="text-xs font-bold uppercase tracking-wider text-slate-300" x-text="t('profile.consultation_badge')">Konsultasi Resmi</span>
                                </div>
                                <span x-show="consultationsList.length > 0" class="px-2 py-0.5 rounded-full bg-blue-600 text-white text-[10px] font-bold" x-text="consultationsList.length + ' Konsultasi'"></span>
                            </div>
                            <h3 class="text-base font-bold text-white" x-text="t('profile.consultation_card_title')">Konsultasi & Pengaduan Obat</h3>
                            <p class="text-xs text-slate-300 leading-relaxed" x-text="t('profile.consultation_card_desc')">
                                Punya pertanyaan aturan minum, mengalami keluhan efek samping, atau ingin mengadukan mutu sediaan obat? Ajukan tiket konsultasi langsung ke tim apoteker MediLens.
                            </p>
                            <button @click="navigate('konsultasi')" type="button" class="w-full py-2.5 bg-[#FFD200] hover:bg-[#F5B700] text-slate-950 font-bold rounded-full text-xs transition cursor-pointer flex items-center justify-center gap-2">
                                <svg class="w-4 h-4 text-slate-900" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8.625 9.75a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H8.25m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H12m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0h-.375m-13.5 3.01c0 1.6 1.123 2.994 2.707 3.227 1.087.16 2.185.283 3.293.369V21l4.184-4.183a1.14 1.14 0 0 1 .778-.332 48.294 48.294 0 0 0 5.83-.498c1.585-.233 2.708-1.626 2.708-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0 0 12 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v5.019Z"/></svg>
                                <span x-text="t('profile.btn_open_consultation')">Buka Layanan Konsultasi Obat →</span>
                            </button>
                        </div>"""

# 4. Beranda Hero Section & Search
old_beranda_hero = """                        <!-- Main Headline & Mission -->
                        <div class="lg:col-span-7 space-y-6">
                            <div class="inline-flex items-center gap-2 text-xs font-bold text-[#0055D3] bg-blue-50 border border-blue-200/70 px-3 py-1 rounded-full shadow-2xs">
                                <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                                <span>Pusat Literasi Farmasi & Antibiotik Resmi</span>
                            </div>

                            <h1 class="text-3xl sm:text-4xl lg:text-5xl font-extrabold text-slate-950 tracking-tight leading-tight">
                                Kenali Obat, <span class="text-[#0055D3]">Pahami Manfaatnya!</span>
                            </h1>

                            <p class="text-sm sm:text-base text-slate-600 leading-relaxed max-w-2xl">
                                MediLens menyajikan referensi komprehensif mengenai antibiotik resmi: mekanisme kerja bakterisid dan bakteriostatik, pedoman dosis terjadwal per 8 jam, pengenalan 6 bentuk sediaan farmasi, serta langkah konkret mencegah krisis resistensi kuman kebal obat.
                            </p>

                            <!-- Primary Search Form (GoApotik Rounded Pill Search) -->
                            <div class="max-w-2xl">
                                <form @submit.prevent="executeSearch(); navigate('pencarian', { q: searchQuery })"
                                      class="bg-white p-2 sm:p-2.5 rounded-full border border-slate-200/90 shadow-md shadow-blue-500/5 flex items-center gap-2">
                                    <div class="relative flex-grow">
                                        <svg class="w-5 h-5 text-slate-400 absolute left-4 top-1/2 -translate-y-1/2 pointer-events-none" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                                            <circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>
                                        </svg>
                                        <input type="text"
                                               x-model="searchQuery"
                                               placeholder="Masukkan nama antibiotik (misal: Amoxicillin, Cefixime)..."
                                               class="w-full pl-11 pr-4 py-2.5 bg-transparent rounded-full text-xs sm:text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none">
                                    </div>
                                    <button type="submit"
                                            class="px-6 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs sm:text-sm font-bold transition cursor-pointer shrink-0 shadow-xs">
                                        Cari Obat
                                    </button>
                                </form>

                                <!-- Popular Quick Search Chips (Clean Medical Pills) -->
                                <div class="mt-3 flex flex-wrap items-center gap-1.5 text-xs text-slate-600">
                                    <span class="font-bold text-slate-800 mr-1 text-xs">Pencarian Populer:</span>"""

new_beranda_hero = """                        <!-- Main Headline & Mission -->
                        <div class="lg:col-span-7 space-y-6">
                            <div class="inline-flex items-center gap-2 text-xs font-bold text-[#0055D3] bg-blue-50 border border-blue-200/70 px-3 py-1 rounded-full shadow-2xs">
                                <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                                <span x-text="t('home.hero_badge')">Pusat Literasi Farmasi & Antibiotik Resmi</span>
                            </div>

                            <h1 class="text-3xl sm:text-4xl lg:text-5xl font-extrabold text-slate-950 tracking-tight leading-tight">
                                <span x-text="t('home.hero_title_1')">Kenali Obat,</span> <span class="text-[#0055D3]" x-text="t('home.hero_title_accent')">Pahami Manfaatnya!</span>
                            </h1>

                            <p class="text-sm sm:text-base text-slate-600 leading-relaxed max-w-2xl" x-text="t('home.hero_desc')">
                                MediLens menyajikan referensi komprehensif mengenai antibiotik resmi: mekanisme kerja bakterisid dan bakteriostatik, pedoman dosis terjadwal per 8 jam, pengenalan 6 bentuk sediaan farmasi, serta langkah konkret mencegah krisis resistensi kuman kebal obat.
                            </p>

                            <!-- Primary Search Form (GoApotik Rounded Pill Search) -->
                            <div class="max-w-2xl">
                                <form @submit.prevent="executeSearch(); navigate('pencarian', { q: searchQuery })"
                                      class="bg-white p-2 sm:p-2.5 rounded-full border border-slate-200/90 shadow-md shadow-blue-500/5 flex items-center gap-2">
                                    <div class="relative flex-grow">
                                        <svg class="w-5 h-5 text-slate-400 absolute left-4 top-1/2 -translate-y-1/2 pointer-events-none" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                                            <circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>
                                        </svg>
                                        <input type="text"
                                               x-model="searchQuery"
                                               :placeholder="t('home.search_placeholder')"
                                               class="w-full pl-11 pr-4 py-2.5 bg-transparent rounded-full text-xs sm:text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none">
                                    </div>
                                    <button type="submit"
                                            class="px-6 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs sm:text-sm font-bold transition cursor-pointer shrink-0 shadow-xs">
                                        <span x-text="t('home.search_btn')">Cari Obat</span>
                                    </button>
                                </form>

                                <!-- Popular Quick Search Chips (Clean Medical Pills) -->
                                <div class="mt-3 flex flex-wrap items-center gap-1.5 text-xs text-slate-600">
                                    <span class="font-bold text-slate-800 mr-1 text-xs" x-text="t('home.popular_search')">Pencarian Populer:</span>"""

# 5. Beranda Pharmacological Indicators
old_indicators = """                        <!-- Right Panel: Clinical Status Matrix (Authentic Medical Data Block) -->
                        <div class="lg:col-span-5 bg-[#F8FAFC] border border-slate-200 rounded-3xl p-6 sm:p-8 space-y-6 shadow-xs">
                            <div class="flex items-center justify-between border-b border-slate-200 pb-4">
                                <h3 class="text-sm font-extrabold text-slate-900">Indikator Farmakologi</h3>
                                <span class="text-xs font-bold text-slate-950 bg-[#FFD200] px-3 py-0.5 rounded-full shadow-2xs">ISO/WHO AMR 2026</span>
                            </div>

                            <div class="space-y-3.5 text-xs">
                                <div class="flex items-start gap-3.5 p-3.5 bg-white rounded-2xl border border-slate-200 shadow-2xs">
                                    <div class="w-8 h-8 rounded-full bg-rose-600 border border-slate-950 text-slate-950 flex items-center justify-center font-bold text-sm shrink-0 shadow-2xs select-none">K</div>
                                    <div>
                                        <h4 class="font-bold text-slate-900">Klasifikasi Obat Keras</h4>
                                        <p class="text-slate-600 mt-0.5 leading-relaxed">Seluruh antibiotik bertanda lingkaran merah bergaris tepi hitam dengan huruf K. Wajib dengan resep dokter resmi.</p>
                                    </div>
                                </div>

                                <div class="flex items-start gap-3.5 p-3.5 bg-white rounded-2xl border border-slate-200 shadow-2xs">
                                    <div class="w-8 h-8 rounded-full bg-blue-50 text-[#0055D3] flex items-center justify-center font-bold text-xs shrink-0 border border-blue-200">24j</div>
                                    <div>
                                        <h4 class="font-bold text-slate-900">Ketepatan Interval Dosis</h4>
                                        <p class="text-slate-600 mt-0.5 leading-relaxed">Aturan 3x sehari wajib diminum tepat per 8 jam (06:00, 14:00, 22:00) guna mempertahankan konsentrasi hambat minimum dalam darah.</p>
                                    </div>
                                </div>

                                <div class="flex items-start gap-3.5 p-3.5 bg-white rounded-2xl border border-slate-200 shadow-2xs">
                                    <div class="w-8 h-8 rounded-full bg-amber-100 text-amber-900 flex items-center justify-center font-bold text-sm shrink-0">!</div>
                                    <div>
                                        <h4 class="font-bold text-slate-900">Bahaya Resistensi Bakteri</h4>
                                        <p class="text-slate-600 mt-0.5 leading-relaxed">Menghentikan obat sebelum tuntas memberi celah bagi kuman bermutasi menjadi galur kebal (superbugs).</p>
                                    </div>
                                </div>
                            </div>
                        </div>"""

new_indicators = """                        <!-- Right Panel: Clinical Status Matrix (Authentic Medical Data Block) -->
                        <div class="lg:col-span-5 bg-[#F8FAFC] border border-slate-200 rounded-3xl p-6 sm:p-8 space-y-6 shadow-xs">
                            <div class="flex items-center justify-between border-b border-slate-200 pb-4">
                                <h3 class="text-sm font-extrabold text-slate-900" x-text="t('home.indicator_title')">Indikator Farmakologi</h3>
                                <span class="text-xs font-bold text-slate-950 bg-[#FFD200] px-3 py-0.5 rounded-full shadow-2xs">ISO/WHO AMR 2026</span>
                            </div>

                            <div class="space-y-3.5 text-xs">
                                <div class="flex items-start gap-3.5 p-3.5 bg-white rounded-2xl border border-slate-200 shadow-2xs">
                                    <div class="w-8 h-8 rounded-full bg-rose-600 border border-slate-950 text-slate-950 flex items-center justify-center font-bold text-sm shrink-0 shadow-2xs select-none">K</div>
                                    <div>
                                        <h4 class="font-bold text-slate-900" x-text="t('home.indicator_1_title')">Klasifikasi Obat Keras</h4>
                                        <p class="text-slate-600 mt-0.5 leading-relaxed" x-text="t('home.indicator_1_desc')">Seluruh antibiotik bertanda lingkaran merah bergaris tepi hitam dengan huruf K. Wajib dengan resep dokter resmi.</p>
                                    </div>
                                </div>

                                <div class="flex items-start gap-3.5 p-3.5 bg-white rounded-2xl border border-slate-200 shadow-2xs">
                                    <div class="w-8 h-8 rounded-full bg-blue-50 text-[#0055D3] flex items-center justify-center font-bold text-xs shrink-0 border border-blue-200">24j</div>
                                    <div>
                                        <h4 class="font-bold text-slate-900" x-text="t('home.indicator_2_title')">Ketepatan Interval Dosis</h4>
                                        <p class="text-slate-600 mt-0.5 leading-relaxed" x-text="t('home.indicator_2_desc')">Aturan 3x sehari wajib diminum tepat per 8 jam (06:00, 14:00, 22:00) guna mempertahankan konsentrasi hambat minimum dalam darah.</p>
                                    </div>
                                </div>

                                <div class="flex items-start gap-3.5 p-3.5 bg-white rounded-2xl border border-slate-200 shadow-2xs">
                                    <div class="w-8 h-8 rounded-full bg-amber-100 text-amber-900 flex items-center justify-center font-bold text-sm shrink-0">!</div>
                                    <div>
                                        <h4 class="font-bold text-slate-900" x-text="t('home.indicator_3_title')">Bahaya Resistensi Bakteri</h4>
                                        <p class="text-slate-600 mt-0.5 leading-relaxed" x-text="t('home.indicator_3_desc')">Menghentikan obat sebelum tuntas memberi celah bagi kuman bermutasi menjadi galur kebal (superbugs).</p>
                                    </div>
                                </div>
                            </div>
                        </div>"""

# 6. Beranda 4 Modules Header
old_modules_header = """            <!-- SECTION: 4 MODUL INFORMASI UTAMA (Asymmetric Structured Grid) -->
            <section class="w-full px-4 sm:px-8 lg:px-10 py-12">
                <div class="mb-8 flex flex-col sm:flex-row sm:items-end justify-between gap-4 border-b border-slate-200 pb-4">
                    <div>
                        <div class="flex items-center gap-2 text-xs font-bold text-[#0055D3] uppercase tracking-wider mb-1">
                            <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                            <span>Edukasi Pasien Terstandar</span>
                        </div>
                        <h2 class="text-xl sm:text-2xl font-extrabold text-slate-950 tracking-tight">Empat Modul Informasi Farmasi</h2>
                        <p class="text-xs sm:text-sm text-slate-600 mt-1">Eksplorasi materi edukasi terstandar medis untuk pemahaman mendalam.</p>
                    </div>
                    <span class="text-xs font-semibold text-slate-500">Pilih modul di bawah untuk mempelajari</span>
                </div>"""

new_modules_header = """            <!-- SECTION: 4 MODUL INFORMASI UTAMA (Asymmetric Structured Grid) -->
            <section class="w-full px-4 sm:px-8 lg:px-10 py-12">
                <div class="mb-8 flex flex-col sm:flex-row sm:items-end justify-between gap-4 border-b border-slate-200 pb-4">
                    <div>
                        <div class="flex items-center gap-2 text-xs font-bold text-[#0055D3] uppercase tracking-wider mb-1">
                            <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                            <span x-text="t('home.modules_badge')">Edukasi Pasien Terstandar</span>
                        </div>
                        <h2 class="text-xl sm:text-2xl font-extrabold text-slate-950 tracking-tight" x-text="t('home.modules_title')">Empat Modul Informasi Farmasi</h2>
                        <p class="text-xs sm:text-sm text-slate-600 mt-1" x-text="t('home.modules_sub')">Eksplorasi materi edukasi terstandar medis untuk pemahaman mendalam.</p>
                    </div>
                    <span class="text-xs font-semibold text-slate-500" x-text="t('home.modules_select')">Pilih modul di bawah untuk mempelajari</span>
                </div>"""

# 7. Beranda Modules Card Buttons and Titles
old_mod1 = """                            <h3 class="text-base font-bold text-slate-950 group-hover:text-[#0055D3] transition">Pengertian dan Fungsi Antibiotik</h3>
                            <p class="text-xs text-slate-600 leading-relaxed">
                                Membahas perbedaan mendasar bakterisid (pembunuh dinding sel kuman) dan bakteriostatik (penghambat protein), serta klasifikasi golongan Penisilin hingga Sefalosporin.
                            </p>
                        </div>
                        <div class="mt-6 pt-4 border-t border-slate-100">
                            <button @click="navigate('pengertian')" class="w-full py-2.5 bg-slate-100 hover:bg-[#0055D3] hover:text-white text-slate-800 rounded-full font-bold text-xs transition cursor-pointer">
                                Buka Materi Modul 1 →
                            </button>"""

new_mod1 = """                            <h3 class="text-base font-bold text-slate-950 group-hover:text-[#0055D3] transition" x-text="t('home.mod_1_title')">Pengertian dan Fungsi Antibiotik</h3>
                            <p class="text-xs text-slate-600 leading-relaxed" x-text="t('home.mod_1_desc')">
                                Membahas perbedaan mendasar bakterisid (pembunuh dinding sel kuman) dan bakteriostatik (penghambat protein), serta klasifikasi golongan Penisilin hingga Sefalosporin.
                            </p>
                        </div>
                        <div class="mt-6 pt-4 border-t border-slate-100">
                            <button @click="navigate('pengertian')" class="w-full py-2.5 bg-slate-100 hover:bg-[#0055D3] hover:text-white text-slate-800 rounded-full font-bold text-xs transition cursor-pointer">
                                <span x-text="t('home.btn_read_module_1')">Buka Materi Modul 1 →</span>
                            </button>"""

old_mod2 = """                            <h3 class="text-base font-bold text-slate-950 group-hover:text-[#0055D3] transition">Aturan Penggunaan yang Benar</h3>
                            <p class="text-xs text-slate-600 leading-relaxed">
                                Pedoman konsumsi disiplin: interval jam presisi per 8 jam, kewajiban menghabiskan resep, bahaya swamedikasi bebas, dan interaksi obat dengan susu atau antasida.
                            </p>
                        </div>
                        <div class="mt-6 pt-4 border-t border-slate-100">
                            <button @click="navigate('aturan')" class="w-full py-2.5 bg-slate-100 hover:bg-[#0055D3] hover:text-white text-slate-800 rounded-full font-bold text-xs transition cursor-pointer">
                                Buka Materi Modul 2 →
                            </button>"""

new_mod2 = """                            <h3 class="text-base font-bold text-slate-950 group-hover:text-[#0055D3] transition" x-text="t('home.mod_2_title')">Aturan Penggunaan yang Benar</h3>
                            <p class="text-xs text-slate-600 leading-relaxed" x-text="t('home.mod_2_desc')">
                                Pedoman konsumsi disiplin: interval jam presisi per 8 jam, kewajiban menghabiskan resep, bahaya swamedikasi bebas, dan interaksi obat dengan susu atau antasida.
                            </p>
                        </div>
                        <div class="mt-6 pt-4 border-t border-slate-100">
                            <button @click="navigate('aturan')" class="w-full py-2.5 bg-slate-100 hover:bg-[#0055D3] hover:text-white text-slate-800 rounded-full font-bold text-xs transition cursor-pointer">
                                <span x-text="t('home.btn_read_module_2')">Buka Materi Modul 2 →</span>
                            </button>"""

old_mod3 = """                            <h3 class="text-base font-bold text-slate-950 group-hover:text-rose-700 transition">Resistensi Antibiotik (AMR)</h3>
                            <p class="text-xs text-slate-600 leading-relaxed">
                                Membedah mutasi bakteri menjadi kebal obat (superbugs), faktor penyebab kegagalan terapi medis, pembengkakan biaya rumah sakit, dan 5 pilar aksi pencegahan.
                            </p>
                        </div>
                        <div class="mt-6 pt-4 border-t border-slate-100">
                            <button @click="navigate('resistensi')" class="w-full py-2.5 bg-slate-100 hover:bg-rose-700 hover:text-white text-slate-800 rounded-full font-bold text-xs transition cursor-pointer">
                                Buka Materi Modul 3 →
                            </button>"""

new_mod3 = """                            <h3 class="text-base font-bold text-slate-950 group-hover:text-rose-700 transition" x-text="t('home.mod_3_title')">Resistensi Antibiotik (AMR)</h3>
                            <p class="text-xs text-slate-600 leading-relaxed" x-text="t('home.mod_3_desc')">
                                Membedah mutasi bakteri menjadi kebal obat (superbugs), faktor penyebab kegagalan terapi medis, pembengkakan biaya rumah sakit, dan 5 pilar aksi pencegahan.
                            </p>
                        </div>
                        <div class="mt-6 pt-4 border-t border-slate-100">
                            <button @click="navigate('resistensi')" class="w-full py-2.5 bg-slate-100 hover:bg-rose-700 hover:text-white text-slate-800 rounded-full font-bold text-xs transition cursor-pointer">
                                <span x-text="t('home.btn_read_module_3')">Buka Materi Modul 3 →</span>
                            </button>"""

old_mod4 = """                            <h3 class="text-base font-bold text-slate-950 group-hover:text-[#0055D3] transition">6 Bentuk Sediaan Antibiotik</h3>
                            <p class="text-xs text-slate-600 leading-relaxed">
                                Karakteristik teknis sediaan tablet kempa, kapsul gelatin, sirup larutan anak, suspensi rekonstitusi 7 hari, injeksi steril parenteral, dan salep kulit topikal.
                            </p>
                        </div>
                        <div class="mt-6 pt-4 border-t border-slate-100">
                            <button @click="navigate('sediaan')" class="w-full py-2.5 bg-slate-100 hover:bg-[#0055D3] hover:text-white text-slate-800 rounded-full font-bold text-xs transition cursor-pointer">
                                Buka Materi Modul 4 →
                            </button>"""

new_mod4 = """                            <h3 class="text-base font-bold text-slate-950 group-hover:text-[#0055D3] transition" x-text="t('home.mod_4_title')">6 Bentuk Sediaan Antibiotik</h3>
                            <p class="text-xs text-slate-600 leading-relaxed" x-text="t('home.mod_4_desc')">
                                Karakteristik teknis sediaan tablet kempa, kapsul gelatin, sirup larutan anak, suspensi rekonstitusi 7 hari, injeksi steril parenteral, dan salep kulit topikal.
                            </p>
                        </div>
                        <div class="mt-6 pt-4 border-t border-slate-100">
                            <button @click="navigate('sediaan')" class="w-full py-2.5 bg-slate-100 hover:bg-[#0055D3] hover:text-white text-slate-800 rounded-full font-bold text-xs transition cursor-pointer">
                                <span x-text="t('home.btn_read_module_4')">Buka Materi Modul 4 →</span>
                            </button>"""

# 8. Beranda Popular Section & Dosage strip
old_popular = """                    <div>
                        <div class="flex items-center gap-2 text-xs font-bold text-[#0055D3] uppercase tracking-wider">
                            <span class="w-2 h-2 rounded-full bg-[#FFD200]"></span>
                            <span>Katalog Molekul Populer</span>
                        </div>
                        <h2 class="text-xl sm:text-2xl font-extrabold text-slate-950 tracking-tight mt-1">Antibiotik Paling Sering Diresepkan</h2>
                        <p class="text-xs sm:text-sm text-slate-600 mt-1">Molekul antibiotik lini pertama yang wajib dikonsumsi dengan resep dokter resmi dan dihabiskan.</p>
                    </div>
                    <button @click="navigate('pencarian')" class="px-5 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold transition flex items-center gap-1.5 cursor-pointer shadow-xs">
                        <span>Buka Katalog Lengkap</span>
                        <span>→</span>
                    </button>"""

new_popular = """                    <div>
                        <div class="flex items-center gap-2 text-xs font-bold text-[#0055D3] uppercase tracking-wider">
                            <span class="w-2 h-2 rounded-full bg-[#FFD200]"></span>
                            <span x-text="t('home.featured_badge')">Katalog Molekul Populer</span>
                        </div>
                        <h2 class="text-xl sm:text-2xl font-extrabold text-slate-950 tracking-tight mt-1" x-text="t('home.featured_title')">Antibiotik Paling Sering Diresepkan</h2>
                        <p class="text-xs sm:text-sm text-slate-600 mt-1" x-text="t('home.featured_desc')">Molekul antibiotik lini pertama yang wajib dikonsumsi dengan resep dokter resmi dan dihabiskan.</p>
                    </div>
                    <button @click="navigate('pencarian')" class="px-5 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold transition flex items-center gap-1.5 cursor-pointer shadow-xs">
                        <span x-text="t('home.btn_view_catalog')">Buka Katalog Lengkap</span>
                        <span>→</span>
                    </button>"""

old_dosage_strip = """                    <div>
                        <div class="flex items-center gap-2 text-xs font-bold text-[#0055D3] uppercase tracking-wider mb-1">
                            <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                            <span>Katalog Farmasetika</span>
                        </div>
                        <h2 class="text-lg sm:text-xl font-extrabold text-slate-950">Daftar Bentuk Sediaan Farmasi</h2>
                        <p class="text-xs text-slate-600">Klik sediaan di bawah untuk menyaring katalog obat secara langsung.</p>
                    </div>
                    <button @click="navigate('sediaan')" class="text-xs font-bold text-[#0055D3] hover:underline">
                        Lihat Panduan Sediaan Lengkap →
                    </button>"""

new_dosage_strip = """                    <div>
                        <div class="flex items-center gap-2 text-xs font-bold text-[#0055D3] uppercase tracking-wider mb-1">
                            <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                            <span x-text="t('home.dosage_badge')">Katalog Farmasetika</span>
                        </div>
                        <h2 class="text-lg sm:text-xl font-extrabold text-slate-950" x-text="t('home.dosage_section_title')">Daftar Bentuk Sediaan Farmasi</h2>
                        <p class="text-xs text-slate-600" x-text="t('home.dosage_section_sub')">Klik sediaan di bawah untuk menyaring katalog obat secara langsung.</p>
                    </div>
                    <button @click="navigate('sediaan')" class="text-xs font-bold text-[#0055D3] hover:underline" x-text="t('home.btn_view_dosage_guide')">
                        Lihat Panduan Sediaan Lengkap →
                    </button>"""

# 9. Katalog Header & Tabs
old_catalog_header = """            <!-- Header Katalog & Subjudul -->
            <div class="border-b border-slate-200 pb-5 flex flex-col md:flex-row md:items-end justify-between gap-4">
                <div>
                    <div class="inline-flex items-center gap-2 text-xs font-bold text-[#0055D3] bg-blue-50 border border-blue-200/70 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                        <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                        <span>Direktori Farmasi Resmi</span>
                    </div>
                    <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-950 tracking-tight mt-1">Katalog Molekul & Sediaan Antibiotik</h1>
                    <p class="text-xs sm:text-sm text-slate-600 mt-1 max-w-3xl">
                        Telusuri sediaan antibiotik berdasarkan target sistem organ tubuh, klasifikasi bentuk sediaan farmasi, dan pedoman kepatuhan minum obat.
                    </p>
                </div>

                <div class="flex items-center gap-2 shrink-0">
                    <button @click="resetFilters()" type="button" class="px-4 py-2 bg-white hover:bg-slate-50 text-slate-800 text-xs font-bold rounded-full transition cursor-pointer border border-slate-200 flex items-center gap-1.5 shadow-2xs">
                        <svg class="w-3.5 h-3.5 text-slate-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M16.023 9.348h4.992v-.001M2.985 19.644v-4.992m0 0h4.992m-4.993 0 3.181 3.183a8.25 8.25 0 0 0 13.803-3.7M4.031 9.865a8.25 8.25 0 0 1 13.803-3.7l3.181 3.182m0-4.991v4.99"/></svg>
                        <span>Reset Filter</span>
                    </button>
                </div>
            </div>"""

new_catalog_header = """            <!-- Header Katalog & Subjudul -->
            <div class="border-b border-slate-200 pb-5 flex flex-col md:flex-row md:items-end justify-between gap-4">
                <div>
                    <div class="inline-flex items-center gap-2 text-xs font-bold text-[#0055D3] bg-blue-50 border border-blue-200/70 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                        <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                        <span x-text="t('catalog.badge')">Direktori Farmasi Resmi</span>
                    </div>
                    <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-950 tracking-tight mt-1" x-text="t('catalog.title')">Katalog Molekul & Sediaan Antibiotik</h1>
                    <p class="text-xs sm:text-sm text-slate-600 mt-1 max-w-3xl" x-text="t('catalog.subtitle')">
                        Telusuri sediaan antibiotik berdasarkan target sistem organ tubuh, klasifikasi bentuk sediaan farmasi, dan pedoman kepatuhan minum obat.
                    </p>
                </div>

                <div class="flex items-center gap-2 shrink-0">
                    <button @click="resetFilters()" type="button" class="px-4 py-2 bg-white hover:bg-slate-50 text-slate-800 text-xs font-bold rounded-full transition cursor-pointer border border-slate-200 flex items-center gap-1.5 shadow-2xs">
                        <svg class="w-3.5 h-3.5 text-slate-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M16.023 9.348h4.992v-.001M2.985 19.644v-4.992m0 0h4.992m-4.993 0 3.181 3.183a8.25 8.25 0 0 0 13.803-3.7M4.031 9.865a8.25 8.25 0 0 1 13.803-3.7l3.181 3.182m0-4.991v4.99"/></svg>
                        <span x-text="t('catalog.reset_btn')">Reset Filter</span>
                    </button>
                </div>
            </div>"""

old_catalog_tabs = """                    <!-- Tab: Semua -->
                    <button @click="applyCategoryTab('semua')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'semua' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/></svg>
                        <span>Semua Katalog</span>
                    </button>

                    <!-- Tab: Tablet -->
                    <button @click="applyCategoryTab('tablet')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'tablet' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-slate-400"></span>
                        <span>Tablet & Kaplet</span>
                    </button>

                    <!-- Tab: Kapsul -->
                    <button @click="applyCategoryTab('kapsul')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'kapsul' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-amber-500"></span>
                        <span>Kapsul Gelatin</span>
                    </button>

                    <!-- Tab: Sirup -->
                    <button @click="applyCategoryTab('sirup')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'sirup' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-orange-500"></span>
                        <span>Sirup Pediatrik</span>
                    </button>

                    <!-- Tab: Suspensi -->
                    <button @click="applyCategoryTab('suspensi')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'suspensi' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-purple-500"></span>
                        <span>Suspensi Kering</span>
                    </button>

                    <!-- Tab: Salep -->
                    <button @click="applyCategoryTab('salep')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'salep' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-rose-500"></span>
                        <span>Salep & Krim Kulit</span>
                    </button>

                    <!-- Tab: Injeksi -->
                    <button @click="applyCategoryTab('injeksi')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'injeksi' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-sky-500"></span>
                        <span>Injeksi Faskes</span>
                    </button>

                    <!-- Tab: Terpopuler -->
                    <button @click="applyCategoryTab('populer')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'populer' ? 'bg-[#FFD200] text-slate-950 font-black shadow-xs' : 'bg-amber-50 text-amber-900 hover:bg-amber-100 border border-amber-200'">
                        <span>★</span>
                        <span>Paling Sering Diresepkan</span>
                    </button>"""

new_catalog_tabs = """                    <!-- Tab: Semua -->
                    <button @click="applyCategoryTab('semua')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'semua' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/></svg>
                        <span x-text="t('catalog.tab_all')">Semua Katalog</span>
                    </button>

                    <!-- Tab: Tablet -->
                    <button @click="applyCategoryTab('tablet')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'tablet' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-slate-400"></span>
                        <span x-text="t('catalog.tab_tablet')">Tablet & Kaplet</span>
                    </button>

                    <!-- Tab: Kapsul -->
                    <button @click="applyCategoryTab('kapsul')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'kapsul' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-amber-500"></span>
                        <span x-text="t('catalog.tab_capsule')">Kapsul Gelatin</span>
                    </button>

                    <!-- Tab: Sirup -->
                    <button @click="applyCategoryTab('sirup')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'sirup' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-orange-500"></span>
                        <span x-text="t('catalog.tab_syrup')">Sirup Pediatrik</span>
                    </button>

                    <!-- Tab: Suspensi -->
                    <button @click="applyCategoryTab('suspensi')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'suspensi' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-purple-500"></span>
                        <span x-text="t('catalog.tab_suspension')">Suspensi Kering</span>
                    </button>

                    <!-- Tab: Salep -->
                    <button @click="applyCategoryTab('salep')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'salep' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-rose-500"></span>
                        <span x-text="t('catalog.tab_ointment')">Salep & Krim Kulit</span>
                    </button>

                    <!-- Tab: Injeksi -->
                    <button @click="applyCategoryTab('injeksi')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'injeksi' ? 'bg-[#0055D3] text-white shadow-xs' : 'bg-[#F8FAFC] text-slate-700 hover:bg-slate-100 border border-slate-200/80'">
                        <span class="w-2 h-2 rounded-full bg-sky-500"></span>
                        <span x-text="t('catalog.tab_injection')">Injeksi Faskes</span>
                    </button>

                    <!-- Tab: Terpopuler -->
                    <button @click="applyCategoryTab('populer')" type="button"
                            class="px-4 py-2.5 rounded-2xl text-xs font-bold transition flex items-center gap-2 cursor-pointer"
                            :class="filterCategoryTab === 'populer' ? 'bg-[#FFD200] text-slate-950 font-black shadow-xs' : 'bg-amber-50 text-amber-900 hover:bg-amber-100 border border-amber-200'">
                        <span>★</span>
                        <span x-text="t('catalog.tab_popular')">Paling Sering Diresepkan</span>
                    </button>"""

# 10. Katalog Sidebar Organ & Dropdowns
old_catalog_sidebar = """                        <div class="border-b border-slate-100 pb-3">
                            <span class="text-[10px] font-bold uppercase tracking-wider text-[#0055D3] block">Filter Anatomi Tubuh</span>
                            <h2 class="text-sm font-extrabold text-slate-950 mt-0.5">Sistem Organ & Infeksi</h2>
                            <p class="text-[11px] text-slate-500">Pilih bagian tubuh yang mengalami gejala infeksi bakteri.</p>
                        </div>"""

new_catalog_sidebar = """                        <div class="border-b border-slate-100 pb-3">
                            <span class="text-[10px] font-bold uppercase tracking-wider text-[#0055D3] block" x-text="t('catalog.filter_anatomy')">Filter Anatomi Tubuh</span>
                            <h2 class="text-sm font-extrabold text-slate-950 mt-0.5" x-text="t('catalog.filter_organ_title')">Sistem Organ & Infeksi</h2>
                            <p class="text-[11px] text-slate-500" x-text="t('catalog.filter_organ_sub')">Pilih bagian tubuh yang mengalami gejala infeksi bakteri.</p>
                        </div>"""

old_class_select = """                        <!-- Filter Golongan Obat Dropdown -->
                        <div class="pt-4 border-t border-slate-100 space-y-2">
                            <label class="block text-[11px] font-bold uppercase tracking-wider text-slate-700">Golongan Farmakologi:</label>
                            <select x-model="filterGolongan" @change="executeSearch()"
                                    class="w-full bg-[#F8FAFC] border border-slate-200 rounded-2xl p-2.5 text-xs text-slate-800 focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#0055D3]">
                                <option value="semua">Semua Golongan Antibiotik</option>"""

new_class_select = """                        <!-- Filter Golongan Obat Dropdown -->
                        <div class="pt-4 border-t border-slate-100 space-y-2">
                            <label class="block text-[11px] font-bold uppercase tracking-wider text-slate-700" x-text="t('catalog.filter_class_label')">Golongan Farmakologi:</label>
                            <select x-model="filterGolongan" @change="executeSearch()"
                                    class="w-full bg-[#F8FAFC] border border-slate-200 rounded-2xl p-2.5 text-xs text-slate-800 focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#0055D3]">
                                <option value="semua" x-text="t('catalog.filter_all_classes')">Semua Golongan Antibiotik</option>"""

old_catalog_search_box = """                            <input type="text"
                                   x-model="searchQuery"
                                   @input.debounce.350ms="executeSearch()"
                                   placeholder="Cari di Kategori Obat (Amoxicillin, Cefixime, Ciprofloxacin)..."
                                   class="w-full bg-transparent text-xs sm:text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none">"""

new_catalog_search_box = """                            <input type="text"
                                   x-model="searchQuery"
                                   @input.debounce.350ms="executeSearch()"
                                   :placeholder="t('catalog.search_placeholder')"
                                   class="w-full bg-transparent text-xs sm:text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none">"""

old_catalog_empty = """                    <!-- Empty State Bila Tidak Ditemukan -->
                    <div x-show="!loadingSearch && getFilteredMedicines().length === 0" x-cloak
                         class="bg-white p-12 rounded-3xl text-center border border-slate-200 space-y-3 shadow-2xs">
                        <div class="w-12 h-12 rounded-full bg-slate-100 text-slate-400 flex items-center justify-center mx-auto text-xl font-bold">?</div>
                        <h4 class="font-bold text-slate-900 text-base">Tidak Ditemukan Obat yang Cocok</h4>
                        <p class="text-xs text-slate-600 max-w-sm mx-auto">Silakan gunakan kata kunci lain atau bersihkan filter organ dan bentuk sediaan Anda.</p>
                        <button @click="resetFilters()" class="px-6 py-2.5 bg-[#0055D3] text-white rounded-full text-xs font-bold cursor-pointer shadow-xs">
                            Tampilkan Semua Obat
                        </button>
                    </div>"""

new_catalog_empty = """                    <!-- Empty State Bila Tidak Ditemukan -->
                    <div x-show="!loadingSearch && getFilteredMedicines().length === 0" x-cloak
                         class="bg-white p-12 rounded-3xl text-center border border-slate-200 space-y-3 shadow-2xs">
                        <div class="w-12 h-12 rounded-full bg-slate-100 text-slate-400 flex items-center justify-center mx-auto text-xl font-bold">?</div>
                        <h4 class="font-bold text-slate-900 text-base" x-text="t('catalog.no_results')">Tidak Ditemukan Obat yang Cocok</h4>
                        <p class="text-xs text-slate-600 max-w-sm mx-auto" x-text="t('catalog.no_results_sub')">Silakan gunakan kata kunci lain atau bersihkan filter organ dan bentuk sediaan Anda.</p>
                        <button @click="resetFilters()" class="px-6 py-2.5 bg-[#0055D3] text-white rounded-full text-xs font-bold cursor-pointer shadow-xs">
                            <span x-text="t('catalog.show_all')">Tampilkan Semua Obat</span>
                        </button>
                    </div>"""

old_more_products = """                    <!-- Bottom "Lihat Produk Lainnya" Button (GoApotik Style Pill) -->
                    <div class="pt-6 pb-2 text-center">
                        <button @click="resetFilters()" type="button"
                                class="inline-flex items-center justify-center px-8 py-3 rounded-full border-2 border-[#0055D3] text-[#0055D3] hover:bg-[#0055D3] hover:text-white font-bold text-xs sm:text-sm transition cursor-pointer shadow-xs">
                            Lihat Produk Lainnya
                        </button>
                    </div>"""

new_more_products = """                    <!-- Bottom "Lihat Produk Lainnya" Button (GoApotik Style Pill) -->
                    <div class="pt-6 pb-2 text-center">
                        <button @click="resetFilters()" type="button"
                                class="inline-flex items-center justify-center px-8 py-3 rounded-full border-2 border-[#0055D3] text-[#0055D3] hover:bg-[#0055D3] hover:text-white font-bold text-xs sm:text-sm transition cursor-pointer shadow-xs">
                            <span x-text="t('catalog.btn_more_products')">Lihat Produk Lainnya</span>
                        </button>
                    </div>"""

# 11. Favorit Header & Empty State
old_fav = """        <div x-show="currentRoute === 'favorit'" x-cloak class="w-full px-4 sm:px-8 lg:px-10 py-10 space-y-6">
            <div class="border-b border-slate-200 pb-4">
                <div class="inline-flex items-center gap-2 text-xs font-bold text-amber-800 bg-amber-50 border border-amber-200 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                    <span class="w-2 h-2 rounded-full bg-amber-500"></span>
                    <span>Koleksi Pribadi</span>
                </div>
                <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-950 tracking-tight mt-1">Daftar Obat Tersimpan</h1>
                <p class="text-xs sm:text-sm text-slate-600 mt-1">Daftar obat yang Anda tandai bintang untuk referensi cepat.</p>
            </div>

            <div x-show="favorites.length === 0" class="bg-white p-12 rounded-3xl text-center border border-slate-200 space-y-3 shadow-2xs">
                <h4 class="font-bold text-slate-900 text-base">Belum Ada Obat Tersimpan</h4>
                <p class="text-xs text-slate-600 max-w-sm mx-auto">Tandai obat di katalog pencarian dengan ikon bintang untuk menyimpannya di sini.</p>
                <button @click="navigate('pencarian')" class="px-6 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold cursor-pointer transition shadow-xs">
                    Buka Katalog Obat →
                </button>
            </div>"""

new_fav = """        <div x-show="currentRoute === 'favorit'" x-cloak class="w-full px-4 sm:px-8 lg:px-10 py-10 space-y-6">
            <div class="border-b border-slate-200 pb-4">
                <div class="inline-flex items-center gap-2 text-xs font-bold text-amber-800 bg-amber-50 border border-amber-200 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                    <span class="w-2 h-2 rounded-full bg-amber-500"></span>
                    <span x-text="t('favorites.badge')">Koleksi Pribadi</span>
                </div>
                <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-950 tracking-tight mt-1" x-text="t('favorites.title')">Daftar Obat Tersimpan</h1>
                <p class="text-xs sm:text-sm text-slate-600 mt-1" x-text="t('favorites.subtitle')">Daftar obat yang Anda tandai bintang untuk referensi cepat.</p>
            </div>

            <div x-show="favorites.length === 0" class="bg-white p-12 rounded-3xl text-center border border-slate-200 space-y-3 shadow-2xs">
                <h4 class="font-bold text-slate-900 text-base" x-text="t('favorites.empty_title')">Belum Ada Obat Tersimpan</h4>
                <p class="text-xs text-slate-600 max-w-sm mx-auto" x-text="t('favorites.empty_desc')">Tandai obat di katalog pencarian dengan ikon bintang untuk menyimpannya di sini.</p>
                <button @click="navigate('pencarian')" class="px-6 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold cursor-pointer transition shadow-xs">
                    <span x-text="t('favorites.btn_explore')">Buka Katalog Obat →</span>
                </button>
            </div>"""

# 12. Riwayat Header & Empty State
old_hist = """        <div x-show="currentRoute === 'riwayat'" x-cloak class="w-full px-4 sm:px-8 lg:px-10 py-10 space-y-6">
            <div class="border-b border-slate-200 pb-4 flex items-center justify-between">
                <div>
                    <div class="inline-flex items-center gap-2 text-xs font-bold text-slate-700 bg-slate-100 border border-slate-200 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                        <span class="w-2 h-2 rounded-full bg-slate-500"></span>
                        <span>Aktivitas Sesi</span>
                    </div>
                    <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-950 tracking-tight mt-1">Riwayat Pencarian Anda</h1>
                </div>
                <button x-show="history.length > 0" @click="clearAllHistory()" type="button" class="px-4 py-2 bg-rose-50 border border-rose-200 text-rose-700 hover:bg-rose-100 text-xs font-bold rounded-full cursor-pointer transition">
                    Hapus Riwayat
                </button>
            </div>

            <div x-show="history.length === 0" class="bg-white p-12 rounded-3xl text-center border border-slate-200 space-y-3 shadow-2xs">
                <h4 class="font-bold text-slate-900 text-base">Belum Ada Riwayat Pencarian</h4>
                <p class="text-xs text-slate-600">Kata kunci pencarian yang Anda masukkan akan tercatat di sini secara lokal.</p>
            </div>"""

new_hist = """        <div x-show="currentRoute === 'riwayat'" x-cloak class="w-full px-4 sm:px-8 lg:px-10 py-10 space-y-6">
            <div class="border-b border-slate-200 pb-4 flex items-center justify-between">
                <div>
                    <div class="inline-flex items-center gap-2 text-xs font-bold text-slate-700 bg-slate-100 border border-slate-200 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                        <span class="w-2 h-2 rounded-full bg-slate-500"></span>
                        <span x-text="t('history.badge')">Aktivitas Sesi</span>
                    </div>
                    <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-950 tracking-tight mt-1" x-text="t('history.title')">Riwayat Pencarian Anda</h1>
                </div>
                <button x-show="history.length > 0" @click="clearAllHistory()" type="button" class="px-4 py-2 bg-rose-50 border border-rose-200 text-rose-700 hover:bg-rose-100 text-xs font-bold rounded-full cursor-pointer transition">
                    <span x-text="t('history.btn_clear')">Hapus Riwayat</span>
                </button>
            </div>

            <div x-show="history.length === 0" class="bg-white p-12 rounded-3xl text-center border border-slate-200 space-y-3 shadow-2xs">
                <h4 class="font-bold text-slate-900 text-base" x-text="t('history.empty_title')">Belum Ada Riwayat Pencarian</h4>
                <p class="text-xs text-slate-600" x-text="t('history.empty_desc')">Kata kunci pencarian yang Anda masukkan akan tercatat di sini secara lokal.</p>
            </div>"""

# 13. Profile Login & Sign up
old_profil_auth = """                            <!-- Tabs Switcher: Login / Sign Up matching Reference -->
                            <div class="flex items-center gap-6 border-b border-slate-100 pb-2">
                                <button type="button" @click="setUserAuthTab('login')"
                                         class="text-xs sm:text-sm pb-2 transition cursor-pointer relative"
                                         :class="userAuthTab === 'login' ? 'text-slate-900 font-extrabold border-b-2 border-[#0055D3]' : 'text-slate-400 hover:text-slate-700 font-semibold'">
                                    Login
                                </button>
                                <button type="button" @click="setUserAuthTab('register')"
                                         class="text-xs sm:text-sm pb-2 transition cursor-pointer relative"
                                         :class="userAuthTab === 'register' ? 'text-slate-900 font-extrabold border-b-2 border-[#0055D3]' : 'text-slate-400 hover:text-slate-700 font-semibold'">
                                    Sign up
                                </button>
                            </div>

                            <!-- Greeting Title -->
                            <div class="space-y-1">
                                <h2 class="text-xl sm:text-2xl font-black text-slate-950 tracking-tight"
                                    x-text="userAuthTab === 'login' ? 'Selamat Datang di MediLens' : 'Daftar Akun Baru'"></h2>
                                <p class="text-xs text-slate-500"
                                   x-text="userAuthTab === 'login' ? 'Silakan masuk untuk mengakses profil kesehatan pasien atau panel manajemen apoteker.' : 'Lengkapi data diri dan preferensi medis untuk terapi obat yang terpersonalisasi.'"></p>
                            </div>"""

new_profil_auth = """                            <!-- Tabs Switcher: Login / Sign Up matching Reference -->
                            <div class="flex items-center gap-6 border-b border-slate-100 pb-2">
                                <button type="button" @click="setUserAuthTab('login')"
                                         class="text-xs sm:text-sm pb-2 transition cursor-pointer relative"
                                         :class="userAuthTab === 'login' ? 'text-slate-900 font-extrabold border-b-2 border-[#0055D3]' : 'text-slate-400 hover:text-slate-700 font-semibold'">
                                    <span x-text="t('profile.tab_login')">Login</span>
                                </button>
                                <button type="button" @click="setUserAuthTab('register')"
                                         class="text-xs sm:text-sm pb-2 transition cursor-pointer relative"
                                         :class="userAuthTab === 'register' ? 'text-slate-900 font-extrabold border-b-2 border-[#0055D3]' : 'text-slate-400 hover:text-slate-700 font-semibold'">
                                    <span x-text="t('profile.tab_signup')">Sign up</span>
                                </button>
                            </div>

                            <!-- Greeting Title -->
                            <div class="space-y-1">
                                <h2 class="text-xl sm:text-2xl font-black text-slate-950 tracking-tight"
                                    x-text="userAuthTab === 'login' ? t('profile.login_title') : t('profile.signup_title')"></h2>
                                <p class="text-xs text-slate-500"
                                   x-text="userAuthTab === 'login' ? t('profile.login_desc') : t('profile.signup_desc')"></p>
                            </div>"""

old_login_fields = """                                    <!-- Username / Email Input Box (Matching Admin UI) -->
                                    <div class="p-3.5 bg-slate-50/90 rounded-2xl border border-slate-200/90 focus-within:border-[#0055D3] focus-within:bg-white focus-within:ring-2 focus-within:ring-[#0055D3]/15 transition relative">
                                        <label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">Nama Pengguna atau Email</label>
                                        <input x-model="userLoginForm.username" type="text" required placeholder="Masukan Email"
                                               class="w-full bg-transparent text-xs sm:text-sm font-semibold text-slate-900 outline-none placeholder-slate-400 pr-4">
                                        <div class="absolute right-3.5 top-1/2 -translate-y-1/2 w-1.5 h-6 bg-gradient-to-b from-[#0055D3] to-[#0284C7] rounded-full"></div>
                                    </div>

                                    <!-- Password Input Box (Matching Admin UI) -->
                                    <div class="p-3.5 bg-slate-50/90 rounded-2xl border border-slate-200/90 focus-within:border-[#0055D3] focus-within:bg-white focus-within:ring-2 focus-within:ring-[#0055D3]/15 transition relative">
                                        <div class="flex items-center justify-between">
                                            <label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">Kata Sandi</label>
                                            <button type="button" @click="userLoginForm.showPassword = !userLoginForm.showPassword"
                                                    class="text-[10px] text-slate-400 hover:text-slate-600 font-bold cursor-pointer">
                                                <span x-text="userLoginForm.showPassword ? 'Sembunyikan' : 'Lihat'"></span>
                                            </button>
                                        </div>
                                        <input x-model="userLoginForm.password" :type="userLoginForm.showPassword ? 'text' : 'password'" required placeholder="Masukkan kata sandi..."
                                               class="w-full bg-transparent text-xs sm:text-sm font-semibold text-slate-900 outline-none placeholder-slate-400 pr-4">
                                    </div>

                                    <!-- Remember Me & Forgot Password Row -->
                                    <div class="flex items-center justify-between text-xs pt-0.5">
                                        <label class="flex items-center gap-2 cursor-pointer text-slate-600 font-medium">
                                            <input type="checkbox" checked class="w-4 h-4 rounded text-[#0055D3] focus:ring-[#0055D3] border-slate-300 cursor-pointer">
                                            <span>Ingat Sesi Saya</span>
                                        </label>
                                        <!-- Tombol Lupa Kata Sandi As Requested -->
                                        <button type="button" @click="openForgotPassword()"
                                                class="text-xs font-semibold text-[#0055D3] hover:underline cursor-pointer">
                                            Lupa Kata Sandi?
                                        </button>
                                    </div>

                                    <!-- Action Buttons Row -->
                                    <div class="pt-2">
                                        <button type="submit" :disabled="userLoginForm.loading"
                                                class="w-full py-3.5 px-6 bg-gradient-to-r from-[#0055D3] to-[#0042A6] hover:from-[#0047B3] hover:to-[#003688] disabled:opacity-60 text-white text-xs sm:text-sm font-bold rounded-2xl shadow-md shadow-blue-600/30 transition cursor-pointer text-center flex items-center justify-center gap-2">
                                            <svg x-show="userLoginForm.loading" class="animate-spin w-4 h-4" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg>
                                            <span x-text="userLoginForm.loading ? 'Memverifikasi...' : 'Login'"></span>
                                        </button>
                                    </div>
                                </form>

                                <!-- Switch Prompt -->
                                <div class="pt-2 text-center text-xs text-slate-500">
                                    <span>Belum memiliki akun?</span>
                                    <button type="button" @click="setUserAuthTab('register')" class="text-[#0055D3] font-bold hover:underline ml-1 cursor-pointer">
                                        Daftar Akun Baru →
                                    </button>
                                </div>"""

new_login_fields = """                                    <!-- Username / Email Input Box (Matching Admin UI) -->
                                    <div class="p-3.5 bg-slate-50/90 rounded-2xl border border-slate-200/90 focus-within:border-[#0055D3] focus-within:bg-white focus-within:ring-2 focus-within:ring-[#0055D3]/15 transition relative">
                                        <label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t('profile.input_login_label')">Nama Pengguna atau Email</label>
                                        <input x-model="userLoginForm.username" type="text" required :placeholder="t('profile.input_login_placeholder')"
                                               class="w-full bg-transparent text-xs sm:text-sm font-semibold text-slate-900 outline-none placeholder-slate-400 pr-4">
                                        <div class="absolute right-3.5 top-1/2 -translate-y-1/2 w-1.5 h-6 bg-gradient-to-b from-[#0055D3] to-[#0284C7] rounded-full"></div>
                                    </div>

                                    <!-- Password Input Box (Matching Admin UI) -->
                                    <div class="p-3.5 bg-slate-50/90 rounded-2xl border border-slate-200/90 focus-within:border-[#0055D3] focus-within:bg-white focus-within:ring-2 focus-within:ring-[#0055D3]/15 transition relative">
                                        <div class="flex items-center justify-between">
                                            <label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t('profile.input_password_label')">Kata Sandi</label>
                                            <button type="button" @click="userLoginForm.showPassword = !userLoginForm.showPassword"
                                                    class="text-[10px] text-slate-400 hover:text-slate-600 font-bold cursor-pointer">
                                                <span x-text="userLoginForm.showPassword ? 'Sembunyikan' : 'Lihat'"></span>
                                            </button>
                                        </div>
                                        <input x-model="userLoginForm.password" :type="userLoginForm.showPassword ? 'text' : 'password'" required :placeholder="t('profile.input_password_placeholder')"
                                               class="w-full bg-transparent text-xs sm:text-sm font-semibold text-slate-900 outline-none placeholder-slate-400 pr-4">
                                    </div>

                                    <!-- Remember Me & Forgot Password Row -->
                                    <div class="flex items-center justify-between text-xs pt-0.5">
                                        <label class="flex items-center gap-2 cursor-pointer text-slate-600 font-medium">
                                            <input type="checkbox" checked class="w-4 h-4 rounded text-[#0055D3] focus:ring-[#0055D3] border-slate-300 cursor-pointer">
                                            <span x-text="t('profile.remember_me')">Ingat Sesi Saya</span>
                                        </label>
                                        <!-- Tombol Lupa Kata Sandi As Requested -->
                                        <button type="button" @click="openForgotPassword()"
                                                class="text-xs font-semibold text-[#0055D3] hover:underline cursor-pointer">
                                            <span x-text="t('profile.forgot_password')">Lupa Kata Sandi?</span>
                                        </button>
                                    </div>

                                    <!-- Action Buttons Row -->
                                    <div class="pt-2">
                                        <button type="submit" :disabled="userLoginForm.loading"
                                                class="w-full py-3.5 px-6 bg-gradient-to-r from-[#0055D3] to-[#0042A6] hover:from-[#0047B3] hover:to-[#003688] disabled:opacity-60 text-white text-xs sm:text-sm font-bold rounded-2xl shadow-md shadow-blue-600/30 transition cursor-pointer text-center flex items-center justify-center gap-2">
                                            <svg x-show="userLoginForm.loading" class="animate-spin w-4 h-4" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg>
                                            <span x-text="userLoginForm.loading ? t('profile.btn_login_loading') : t('profile.btn_login')">Login</span>
                                        </button>
                                    </div>
                                </form>

                                <!-- Switch Prompt -->
                                <div class="pt-2 text-center text-xs text-slate-500">
                                    <span x-text="t('profile.no_account')">Belum memiliki akun?</span>
                                    <button type="button" @click="setUserAuthTab('register')" class="text-[#0055D3] font-bold hover:underline ml-1 cursor-pointer">
                                        <span x-text="t('profile.link_signup')">Daftar Akun Baru →</span>
                                    </button>
                                </div>"""

old_profile_visual_card = """                        <!-- HERO TYPOGRAPHY: "Kenali Obat, Pahami Manfaatnya." (AS REQUESTED) -->
                        <div class="relative z-10 p-6 sm:p-10 lg:p-16 xl:p-20 text-white select-none max-w-lg xl:max-w-xl">
                            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-[10px] sm:text-[11px] font-extrabold bg-white/15 backdrop-blur-xs text-white border border-white/25 mb-4 sm:mb-5 shadow-xs">
                                <span class="w-2 h-2 rounded-full bg-[#FFD200] animate-pulse"></span>
                                <span>Portal Akun & Formularium</span>
                            </div>

                            <!-- Big 4-Line Stacked Statement matching Admin Reference -->
                            <div class="space-y-0.5 font-black text-3xl sm:text-5xl lg:text-[56px] tracking-tight leading-[1.05] drop-shadow-md">
                                <div class="text-white">Kenali</div>
                                <div class="text-white">Obat,</div>
                                <div class="text-white/85">Pahami</div>
                                <div class="text-[#FFD200] drop-shadow-lg">Manfaatnya.</div>
                            </div>

                            <p class="text-[11px] sm:text-sm text-blue-100/90 font-medium mt-4 sm:mt-6 leading-relaxed max-w-sm drop-shadow-xs">
                                Catat riwayat alergi obat antibiotik Anda, pantau pedoman kepatuhan minum obat, dan konsultasi formularium terstandar farmasi.
                            </p>
                        </div>"""

new_profile_visual_card = """                        <!-- HERO TYPOGRAPHY: "Kenali Obat, Pahami Manfaatnya." (AS REQUESTED) -->
                        <div class="relative z-10 p-6 sm:p-10 lg:p-16 xl:p-20 text-white select-none max-w-lg xl:max-w-xl">
                            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-[10px] sm:text-[11px] font-extrabold bg-white/15 backdrop-blur-xs text-white border border-white/25 mb-4 sm:mb-5 shadow-xs">
                                <span class="w-2 h-2 rounded-full bg-[#FFD200] animate-pulse"></span>
                                <span x-text="t('profile.portal_badge')">Portal Akun & Formularium</span>
                            </div>

                            <!-- Big 4-Line Stacked Statement matching Admin Reference -->
                            <div class="space-y-0.5 font-black text-3xl sm:text-5xl lg:text-[56px] tracking-tight leading-[1.05] drop-shadow-md">
                                <div class="text-white" x-text="t('profile.hero_1')">Kenali</div>
                                <div class="text-white" x-text="t('profile.hero_2')">Obat,</div>
                                <div class="text-white/85" x-text="t('profile.hero_3')">Pahami</div>
                                <div class="text-[#FFD200] drop-shadow-lg" x-text="t('profile.hero_4')">Manfaatnya.</div>
                            </div>

                            <p class="text-[11px] sm:text-sm text-blue-100/90 font-medium mt-4 sm:mt-6 leading-relaxed max-w-sm drop-shadow-xs" x-text="t('profile.portal_desc')">
                                Catat riwayat alergi obat antibiotik Anda, pantau pedoman kepatuhan minum obat, dan konsultasi formularium terstandar farmasi.
                            </p>
                        </div>"""

# 14. Monograf Modal
old_modal_content = """                        <!-- Lingkaran K BPOM Authentic -->
                        <span class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-extrabold bg-rose-50 text-rose-700 border border-rose-200 whitespace-nowrap shadow-2xs">
                            <span class="w-3.5 h-3.5 rounded-full bg-rose-600 border border-slate-900 text-slate-900 text-[8px] font-black flex items-center justify-center shrink-0">K</span>
                            <span>Resep Dokter</span>
                        </span>"""

new_modal_content = """                        <!-- Lingkaran K BPOM Authentic -->
                        <span class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-extrabold bg-rose-50 text-rose-700 border border-rose-200 whitespace-nowrap shadow-2xs">
                            <span class="w-3.5 h-3.5 rounded-full bg-rose-600 border border-slate-900 text-slate-900 text-[8px] font-black flex items-center justify-center shrink-0">K</span>
                            <span x-text="t('modal.prescription_badge')">Resep Dokter</span>
                        </span>"""

old_modal_sections = """                    <!-- Sediaan -->
                    <div>
                        <strong class="text-slate-800 block mb-1 uppercase tracking-wider text-[10px] font-bold">Bentuk Sediaan Terdaftar:</strong>
                        <div class="flex flex-wrap gap-1.5">
                            <template x-for="f in (Array.isArray(activeModal?.dosage_forms) ? activeModal?.dosage_forms : [activeModal?.dosage_forms || 'Tablet'])" :key="f">
                                <span class="px-2.5 py-1 bg-slate-100 text-slate-800 rounded-lg font-semibold text-[11px] border border-slate-200/70" x-text="f"></span>
                            </template>
                        </div>
                    </div>

                    <!-- Indikasi -->
                    <div class="p-3.5 sm:p-4 bg-[#F8FAFC] rounded-xl sm:rounded-2xl border border-slate-200">
                        <strong class="text-slate-950 block mb-1 font-extrabold text-xs">Indikasi Terapeutik:</strong>
                        <p class="text-slate-700 leading-relaxed" x-text="activeModal?.indications"></p>
                    </div>

                    <!-- Cara Kerja -->
                    <div class="p-3.5 sm:p-4 bg-[#F8FAFC] rounded-xl sm:rounded-2xl border border-slate-200">
                        <strong class="text-slate-950 block mb-1 font-extrabold text-xs">Mekanisme Kerja Farmakologi:</strong>
                        <p class="text-slate-700 leading-relaxed" x-text="activeModal?.mechanism_summary"></p>
                    </div>

                    <!-- Aturan & Dosis -->
                    <div class="p-3.5 sm:p-4 bg-blue-50/70 rounded-xl sm:rounded-2xl border border-blue-200">
                        <strong class="text-[#0055D3] block mb-1 font-extrabold text-xs">Aturan Penggunaan dan Jadwal Dosis:</strong>
                        <p class="text-slate-800 leading-relaxed" x-text="activeModal?.usage_instructions"></p>
                        <p class="mt-1.5 font-bold text-[#0055D3]">Pedoman Dosis Acuan: <span class="text-slate-800 font-semibold" x-text="activeModal?.dosage_guide"></span></p>
                    </div>

                    <!-- Perhatian & Kontraindikasi -->
                    <div class="p-3.5 sm:p-4 bg-rose-50/70 rounded-xl sm:rounded-2xl border border-rose-200">
                        <strong class="text-rose-950 block mb-1 font-extrabold text-xs">Perhatian Khusus:</strong>
                        <p class="text-rose-900 leading-relaxed" x-text="activeModal?.precautions"></p>
                        <p class="mt-1.5 font-bold text-rose-950">Kontraindikasi: <span class="text-rose-900 font-semibold" x-text="activeModal?.contraindications"></span></p>
                    </div>

                    <!-- Efek Samping -->
                    <div class="p-3.5 sm:p-4 bg-[#F8FAFC] rounded-xl sm:rounded-2xl border border-slate-200">
                        <strong class="text-slate-950 block mb-1 font-extrabold text-xs">Efek Samping Umum:</strong>
                        <p class="text-slate-700 leading-relaxed" x-text="activeModal?.side_effects"></p>
                    </div>"""

new_modal_sections = """                    <!-- Sediaan -->
                    <div>
                        <strong class="text-slate-800 block mb-1 uppercase tracking-wider text-[10px] font-bold" x-text="t('modal.dosage_forms_label')">Bentuk Sediaan Terdaftar:</strong>
                        <div class="flex flex-wrap gap-1.5">
                            <template x-for="f in (Array.isArray(activeModal?.dosage_forms) ? activeModal?.dosage_forms : [activeModal?.dosage_forms || 'Tablet'])" :key="f">
                                <span class="px-2.5 py-1 bg-slate-100 text-slate-800 rounded-lg font-semibold text-[11px] border border-slate-200/70" x-text="f"></span>
                            </template>
                        </div>
                    </div>

                    <!-- Indikasi -->
                    <div class="p-3.5 sm:p-4 bg-[#F8FAFC] rounded-xl sm:rounded-2xl border border-slate-200">
                        <strong class="text-slate-950 block mb-1 font-extrabold text-xs" x-text="t('modal.tab_indications')">Indikasi Terapeutik:</strong>
                        <p class="text-slate-700 leading-relaxed" x-text="activeModal?.indications"></p>
                    </div>

                    <!-- Cara Kerja -->
                    <div class="p-3.5 sm:p-4 bg-[#F8FAFC] rounded-xl sm:rounded-2xl border border-slate-200">
                        <strong class="text-slate-950 block mb-1 font-extrabold text-xs" x-text="t('modal.tab_mechanism')">Mekanisme Kerja Farmakologi:</strong>
                        <p class="text-slate-700 leading-relaxed" x-text="activeModal?.mechanism_summary"></p>
                    </div>

                    <!-- Aturan & Dosis -->
                    <div class="p-3.5 sm:p-4 bg-blue-50/70 rounded-xl sm:rounded-2xl border border-blue-200">
                        <strong class="text-[#0055D3] block mb-1 font-extrabold text-xs" x-text="t('modal.tab_dosage')">Aturan Penggunaan dan Jadwal Dosis:</strong>
                        <p class="text-slate-800 leading-relaxed" x-text="activeModal?.usage_instructions"></p>
                        <p class="mt-1.5 font-bold text-[#0055D3]"><span x-text="t('modal.dosage_guide_label')">Pedoman Dosis Acuan:</span> <span class="text-slate-800 font-semibold" x-text="activeModal?.dosage_guide"></span></p>
                    </div>

                    <!-- Perhatian & Kontraindikasi -->
                    <div class="p-3.5 sm:p-4 bg-rose-50/70 rounded-xl sm:rounded-2xl border border-rose-200">
                        <strong class="text-rose-950 block mb-1 font-extrabold text-xs" x-text="t('modal.tab_precautions')">Perhatian Khusus:</strong>
                        <p class="text-rose-900 leading-relaxed" x-text="activeModal?.precautions"></p>
                        <p class="mt-1.5 font-bold text-rose-950"><span x-text="t('modal.contraindications_label')">Kontraindikasi:</span> <span class="text-rose-900 font-semibold" x-text="activeModal?.contraindications"></span></p>
                    </div>

                    <!-- Efek Samping -->
                    <div class="p-3.5 sm:p-4 bg-[#F8FAFC] rounded-xl sm:rounded-2xl border border-slate-200">
                        <strong class="text-slate-950 block mb-1 font-extrabold text-xs" x-text="t('modal.tab_side_effects')">Efek Samping Umum:</strong>
                        <p class="text-slate-700 leading-relaxed" x-text="activeModal?.side_effects"></p>
                    </div>"""

old_modal_close_btn = """                    <button @click="closeModal()" type="button"
                            class="w-full sm:w-auto px-6 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold cursor-pointer transition shadow-xs text-center">
                        Tutup Jendela Monograf
                    </button>"""

new_modal_close_btn = """                    <button @click="closeModal()" type="button"
                            class="w-full sm:w-auto px-6 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold cursor-pointer transition shadow-xs text-center">
                        <span x-text="t('modal.btn_close')">Tutup Jendela Monograf</span>
                    </button>"""

# 15. Footer
old_footer = """                    <p class="text-xs text-slate-400 leading-relaxed max-w-md">
                        Platform referensi obat antibiotik resmi yang berfokus pada edukasi dosis tepat waktu, penjelasan bentuk sediaan farmasetika, dan kampanye pencegahan resistensi antimikroba (AMR).
                    </p>
                    <p class="text-xs font-extrabold text-[#FFD200]">Slogan: Kenali Obat, Pahami Manfaatnya!</p>
                </div>

                <div>
                    <h4 class="font-bold text-white uppercase tracking-wider mb-3">Navigasi Utama</h4>
                    <ul class="space-y-2">
                        <li><a @click.prevent="navigate('beranda')" href="#/beranda" class="hover:text-white transition cursor-pointer">Beranda</a></li>
                        <li><a @click.prevent="navigate('pencarian')" href="#/pencarian" class="hover:text-white transition cursor-pointer">Katalog & Pencarian</a></li>
                        <li><a @click.prevent="navigate('favorit')" href="#/favorit" class="hover:text-white transition cursor-pointer">Obat Tersimpan</a></li>
                        <li><a @click.prevent="navigate('riwayat')" href="#/riwayat" class="hover:text-white transition cursor-pointer">Riwayat Pencarian</a></li>
                        <li><a @click.prevent="navigate('profil')" href="#/profil" class="hover:text-white transition cursor-pointer">Profil & Alergi</a></li>
                        <li><a @click.prevent="navigate('admin')" href="#/admin" class="hover:text-white transition cursor-pointer text-[#FFD200] font-bold">Kelola Obat (Admin)</a></li>
                    </ul>
                </div>

                <div>
                    <h4 class="font-bold text-white uppercase tracking-wider mb-3">Modul Edukasi Farmasi</h4>
                    <ul class="space-y-2">
                        <li><a @click.prevent="navigate('pengertian')" href="#/pengertian" class="hover:text-white transition cursor-pointer">Pengertian & Fungsi</a></li>
                        <li><a @click.prevent="navigate('aturan')" href="#/aturan" class="hover:text-white transition cursor-pointer">Aturan Penggunaan Benar</a></li>
                        <li><a @click.prevent="navigate('resistensi')" href="#/resistensi" class="hover:text-white transition cursor-pointer">Resistensi Antibiotik (AMR)</a></li>
                        <li><a @click.prevent="navigate('sediaan')" href="#/sediaan" class="hover:text-white transition cursor-pointer">6 Bentuk Sediaan Obat</a></li>
                    </ul>
                </div>
            </div>

            <div class="mt-10 pt-6 border-t border-slate-800 flex flex-col sm:flex-row items-center justify-between text-[11px] text-slate-500 gap-2">
                <p>&copy; 2026 MediLens Project. Hak cipta materi edukasi dilindungi.</p>
                <p>Pemberitahuan Medis: Informasi ini murni untuk edukasi literasi farmasi dan bukan pengganti diagnosis dokter.</p>
            </div>"""

new_footer = """                    <p class="text-xs text-slate-400 leading-relaxed max-w-md" x-text="t('footer.desc')">
                        Platform referensi obat antibiotik resmi yang berfokus pada edukasi dosis tepat waktu, penjelasan bentuk sediaan farmasetika, dan kampanye pencegahan resistensi antimikroba (AMR).
                    </p>
                    <p class="text-xs font-extrabold text-[#FFD200]" x-text="t('footer.slogan')">Slogan: Kenali Obat, Pahami Manfaatnya!</p>
                </div>

                <div>
                    <h4 class="font-bold text-white uppercase tracking-wider mb-3" x-text="t('footer.nav_title')">Navigasi Utama</h4>
                    <ul class="space-y-2">
                        <li><a @click.prevent="navigate('beranda')" href="#/beranda" class="hover:text-white transition cursor-pointer" x-text="t('nav.home')">Beranda</a></li>
                        <li><a @click.prevent="navigate('pencarian')" href="#/pencarian" class="hover:text-white transition cursor-pointer" x-text="t('nav.catalog')">Katalog & Pencarian</a></li>
                        <li><a @click.prevent="navigate('favorit')" href="#/favorit" class="hover:text-white transition cursor-pointer" x-text="t('nav.favorites')">Obat Tersimpan</a></li>
                        <li><a @click.prevent="navigate('riwayat')" href="#/riwayat" class="hover:text-white transition cursor-pointer" x-text="t('nav.history')">Riwayat Pencarian</a></li>
                        <li><a @click.prevent="navigate('profil')" href="#/profil" class="hover:text-white transition cursor-pointer" x-text="t('nav.account')">Profil & Alergi</a></li>
                        <li><a @click.prevent="navigate('admin')" href="#/admin" class="hover:text-white transition cursor-pointer text-[#FFD200] font-bold" x-text="t('nav.admin')">Kelola Obat (Admin)</a></li>
                    </ul>
                </div>

                <div>
                    <h4 class="font-bold text-white uppercase tracking-wider mb-3" x-text="t('footer.edu_title')">Modul Edukasi Farmasi</h4>
                    <ul class="space-y-2">
                        <li><a @click.prevent="navigate('pengertian')" href="#/pengertian" class="hover:text-white transition cursor-pointer" x-text="t('nav.education_1')">Pengertian & Fungsi</a></li>
                        <li><a @click.prevent="navigate('aturan')" href="#/aturan" class="hover:text-white transition cursor-pointer" x-text="t('nav.education_2')">Aturan Penggunaan Benar</a></li>
                        <li><a @click.prevent="navigate('resistensi')" href="#/resistensi" class="hover:text-white transition cursor-pointer" x-text="t('nav.education_3')">Resistensi Antibiotik (AMR)</a></li>
                        <li><a @click.prevent="navigate('sediaan')" href="#/sediaan" class="hover:text-white transition cursor-pointer" x-text="t('nav.education_4')">6 Bentuk Sediaan Obat</a></li>
                    </ul>
                </div>
            </div>

            <div class="mt-10 pt-6 border-t border-slate-800 flex flex-col sm:flex-row items-center justify-between text-[11px] text-slate-500 gap-2">
                <p x-text="t('footer.rights')">&copy; 2026 MediLens Project. Hak cipta materi edukasi dilindungi.</p>
                <p x-text="t('footer.disclaimer')">Pemberitahuan Medis: Informasi ini murni untuk edukasi literasi farmasi dan bukan pengganti diagnosis dokter.</p>
            </div>"""

replacements = [
    (old_desktop_nav, new_desktop_nav, 'Desktop Navbar Consultation'),
    (old_mobile_nav, new_mobile_nav, 'Mobile Drawer Consultation'),
    (old_profile_consultation, new_profile_consultation, 'Profile Consultation Card'),
    (old_beranda_hero, new_beranda_hero, 'Beranda Hero'),
    (old_indicators, new_indicators, 'Pharmacological Indicators'),
    (old_modules_header, new_modules_header, 'Modules Header'),
    (old_mod1, new_mod1, 'Module 1'),
    (old_mod2, new_mod2, 'Module 2'),
    (old_mod3, new_mod3, 'Module 3'),
    (old_mod4, new_mod4, 'Module 4'),
    (old_popular, new_popular, 'Popular Section'),
    (old_dosage_strip, new_dosage_strip, 'Dosage Strip'),
    (old_catalog_header, new_catalog_header, 'Catalog Header'),
    (old_catalog_tabs, new_catalog_tabs, 'Catalog Tabs'),
    (old_catalog_sidebar, new_catalog_sidebar, 'Catalog Sidebar'),
    (old_class_select, new_class_select, 'Catalog Class Select'),
    (old_catalog_search_box, new_catalog_search_box, 'Catalog Search Box'),
    (old_catalog_empty, new_catalog_empty, 'Catalog Empty State'),
    (old_more_products, new_more_products, 'More Products Button'),
    (old_fav, new_fav, 'Favorites'),
    (old_hist, new_hist, 'History'),
    (old_profil_auth, new_profil_auth, 'Profile Auth'),
    (old_login_fields, new_login_fields, 'Profile Login Fields'),
    (old_profile_visual_card, new_profile_visual_card, 'Profile Visual Card'),
    (old_modal_content, new_modal_content, 'Modal Badges'),
    (old_modal_sections, new_modal_sections, 'Modal Sections'),
    (old_modal_close_btn, new_modal_close_btn, 'Modal Close Button'),
    (old_footer, new_footer, 'Footer')
]

for old, new, label in replacements:
    if old in content:
        content = content.replace(old, new, 1)
        print(f"[OK] Replaced: {label}")
    else:
        print(f"[FAIL] Target not found for: {label}")

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Patching finished!")
