import re

with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# -----------------------------------------------------------------------------
# 1. Bump cache busters to v4
# -----------------------------------------------------------------------------
html = re.sub(r'js/storage\.js\?v=[^\'"]+', 'js/storage.js?v=20261122_v4', html)
html = re.sub(r'js/i18n\.js\?v=[^\'"]+', 'js/i18n.js?v=20261122_v4', html)
html = re.sub(r'js/api\.js\?v=[^\'"]+', 'js/api.js?v=20261122_v4', html)
html = re.sub(r'js/app\.js\?v=[^\'"]+', 'js/app.js?v=20261122_v4', html)
html = re.sub(r'js/alpine\.min\.js\?v=[^\'"]+', 'js/alpine.min.js?v=20261122_v4', html)

# -----------------------------------------------------------------------------
# 7. VIEW 10: PROFIL REGISTER FORM
# -----------------------------------------------------------------------------
# Locate register form inner
reg_start = html.find('<!-- 1. Pilihan Foto Profil / Avatar + Upload Foto Sendiri -->')
reg_end = html.find('<!-- Footer Link to Home -->')

if reg_start != -1 and reg_end != -1:
    old_slice = html[reg_start:reg_end]
    
    # We replace labels, placeholders, and buttons within old_slice
    new_slice = old_slice
    new_slice = new_slice.replace('<label class="block text-[11px] font-bold uppercase tracking-wider text-slate-600">Pilih Foto Profil Pasien:</label>',
                                  '<label class="block text-[11px] font-bold uppercase tracking-wider text-slate-600" x-text="t(\'profile.choose_avatar\')">Pilih Foto Profil Pasien:</label>')
    new_slice = new_slice.replace('<span x-text="userRegisterForm.uploadingAvatar ? \'Mengunggah...\' : \'Unggah Foto Sendiri\'"></span>',
                                  '<span x-text="userRegisterForm.uploadingAvatar ? t(\'profile.uploading\') : t(\'profile.upload_own_photo\')"></span>')
    new_slice = new_slice.replace('<div class="font-bold text-[#0055D3]">Foto Sendiri Terpilih</div>',
                                  '<div class="font-bold text-[#0055D3]" x-text="t(\'profile.custom_photo_selected\')">Foto Sendiri Terpilih</div>')
    new_slice = new_slice.replace('<div class="text-slate-500">Foto kustom akan digunakan untuk profil Anda</div>',
                                  '<div class="text-slate-500" x-text="t(\'profile.custom_photo_desc\')">Foto kustom akan digunakan untuk profil Anda</div>')
    new_slice = new_slice.replace('>Batal</button>',
                                  ' x-text="t(\'profile.cancel\')">Batal</button>')
    new_slice = new_slice.replace('<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">Nama Lengkap *</label>',
                                  '<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t(\'profile.fullname_label\')">Nama Lengkap *</label>')
    new_slice = new_slice.replace('placeholder="Contoh: Siti Rahma"',
                                  ':placeholder="t(\'profile.fullname_placeholder\')"')
    new_slice = new_slice.replace('<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">Nama Pengguna *</label>',
                                  '<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t(\'profile.username_label\')">Nama Pengguna *</label>')
    new_slice = new_slice.replace('placeholder="Contoh: sitirahma"',
                                  ':placeholder="t(\'profile.username_placeholder\')"')
    new_slice = new_slice.replace('<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">Email *</label>',
                                  '<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t(\'profile.email_label\')">Email *</label>')
    new_slice = new_slice.replace('placeholder="siti@email.com"',
                                  ':placeholder="t(\'profile.email_placeholder\')"')
    new_slice = new_slice.replace('<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">No. Telepon / WA</label>',
                                  '<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t(\'profile.phone_label\')">No. Telepon / WA</label>')
    new_slice = new_slice.replace('placeholder="081234567890"',
                                  ':placeholder="t(\'profile.phone_placeholder\')"')
    new_slice = new_slice.replace('<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">Golongan Darah</label>',
                                  '<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t(\'profile.blood_type_label\')">Golongan Darah</label>')
    new_slice = new_slice.replace('<option value="Belum Cek">Belum Cek / Belum Tahu</option>',
                                  '<option value="Belum Cek" x-text="t(\'profile.blood_type_unknown\')">Belum Cek / Belum Tahu</option>')
    new_slice = new_slice.replace('<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">Kondisi Fisiologis</label>',
                                  '<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t(\'profile.condition_label\')">Kondisi Fisiologis</label>')
    new_slice = new_slice.replace('<option value="Dewasa Sehat">Dewasa Sehat</option>',
                                  '<option value="Dewasa Sehat" x-text="t(\'profile.condition_healthy\')">Dewasa Sehat</option>')
    new_slice = new_slice.replace('<option value="Ibu Hamil">Ibu Hamil</option>',
                                  '<option value="Ibu Hamil" x-text="t(\'profile.condition_pregnant\')">Ibu Hamil</option>')
    new_slice = new_slice.replace('<option value="Ibu Menyusui">Ibu Menyusui</option>',
                                  '<option value="Ibu Menyusui" x-text="t(\'profile.condition_breastfeeding\')">Ibu Menyusui</option>')
    new_slice = new_slice.replace('<option value="Lansia (>65 Tahun)">Lansia (>65 Tahun)</option>',
                                  '<option value="Lansia (>65 Tahun)" x-text="t(\'profile.condition_elderly\')">Lansia (>65 Tahun)</option>')
    new_slice = new_slice.replace('<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">Riwayat Alergi Obat (Bila Ada)</label>',
                                  '<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t(\'profile.allergy_label\')">Riwayat Alergi Obat (Bila Ada)</label>')
    new_slice = new_slice.replace('placeholder="Contoh: Alergi Amoxicillin (kulit bentol gatal)."',
                                  ':placeholder="t(\'profile.allergy_placeholder\')"')
    new_slice = new_slice.replace('<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">Kata Sandi (Min 6) *</label>',
                                  '<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t(\'profile.password_label\')">Kata Sandi (Min 6) *</label>')
    new_slice = new_slice.replace('placeholder="Min 6 karakter..."',
                                  ':placeholder="t(\'profile.password_placeholder\')"')
    new_slice = new_slice.replace('<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5">Konfirmasi Sandi *</label>',
                                  '<label class="block text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-0.5" x-text="t(\'profile.confirm_password_label\')">Konfirmasi Sandi *</label>')
    new_slice = new_slice.replace('placeholder="Ulangi sandi..."',
                                  ':placeholder="t(\'profile.confirm_password_placeholder\')"')
    new_slice = new_slice.replace('<span x-text="userRegisterForm.loading ? \'Mendaftarkan...\' : \'Daftarkan Akun Pasien\'"></span>',
                                  '<span x-text="userRegisterForm.loading ? t(\'profile.btn_register_loading\') : t(\'profile.btn_register\')">Daftarkan Akun Pasien</span>')
    new_slice = new_slice.replace('<span>Sudah memiliki akun?</span>',
                                  '<span x-text="t(\'profile.has_account\')">Sudah memiliki akun?</span>')
    new_slice = new_slice.replace('Masuk ke Akun Anda →\n                                    </button>',
                                  '<span x-text="t(\'profile.link_login_action\')">Masuk ke Akun Anda →</span>\n                                    </button>')
    
    html = html[:reg_start] + new_slice + html[reg_end:]
    print('View 10 (Profile register form) successfully patched.')

# Logged-in profile section
old_logged_profile = '''                                <div class="flex flex-wrap items-center gap-2">
                                    <h1 class="text-xl sm:text-2xl font-black text-slate-950 tracking-tight" x-text="userProfile?.name || 'Pasien MediLens'"></h1>
                                    <span class="px-2.5 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider"
                                          :class="userProfile?.role === 'admin' ? 'bg-amber-100 text-amber-900 border border-amber-300' : 'bg-blue-50 text-[#0055D3] border border-blue-200'"
                                          x-text="userProfile?.role === 'admin' ? 'Apoteker Administrator' : 'Pasien Terverifikasi'"></span>
                                </div>
                                <div class="flex flex-wrap items-center gap-3 text-xs text-slate-500 font-medium">
                                    <span class="text-[#0055D3] font-bold" x-text="'@' + (userProfile?.username || 'user')"></span>
                                    <span>•</span>
                                    <span x-text="userProfile?.email || 'email@medilens.id'"></span>
                                    <span x-show="userProfile?.phone">•</span>
                                    <span x-show="userProfile?.phone" x-text="userProfile?.phone"></span>
                                </div>
                                <div class="pt-1 flex flex-wrap gap-2 text-[11px]">
                                    <span class="px-2.5 py-0.5 bg-slate-100 text-slate-700 rounded-lg font-semibold" x-text="'Gol. Darah: ' + (userProfile?.blood_type || '-')"></span>
                                    <span class="px-2.5 py-0.5 bg-blue-50 text-[#0055D3] rounded-lg font-semibold" x-text="'Kondisi: ' + (userProfile?.special_condition || 'Dewasa Sehat')"></span>
                                    <span class="px-2.5 py-0.5 bg-slate-100 text-slate-600 rounded-lg font-semibold" x-text="'Bergabung: ' + (userProfile?.member_since || '2026')"></span>
                                </div>
                            </div>
                        </div>

                        <!-- Tombol Tindakan Akun -->
                        <div class="flex flex-wrap items-center gap-2.5 w-full sm:w-auto shrink-0">
                            <!-- Shortcut Kelola Formularium khusus Administrator -->
                            <template x-if="userProfile?.role === 'admin'">
                                <button @click="navigate('admin')" type="button"
                                        class="flex-1 sm:flex-none px-4 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold transition flex items-center justify-center gap-1.5 cursor-pointer shadow-xs">
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M10.5 6h9.75M10.5 6a1.5 1.5 0 1 1-3 0m3 0a1.5 1.5 0 1 0-3 0M3.75 6H7.5m3 12h9.75m-9.75 0a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m-3.75 0H7.5m9-6h3.75m-3.75 0a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m-9.75 0h9.75"/></svg>
                                    <span>Kelola Formularium (Admin)</span>
                                </button>
                            </template>
                            <button @click="openEditProfile()" type="button"
                                    class="flex-1 sm:flex-none px-4 py-2.5 bg-slate-100 hover:bg-slate-200 text-slate-800 rounded-full text-xs font-bold transition flex items-center justify-center gap-1.5 cursor-pointer shadow-2xs">
                                <svg class="w-3.5 h-3.5 text-slate-600" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="m16.862 4.487 1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L6.832 19.82a4.5 4.5 0 0 1-1.897 1.13l-2.685.8.8-2.685a4.5 4.5 0 0 1 1.13-1.897L16.863 4.487zm0 0L19.5 7.125"/></svg>
                                <span>Edit Profil & Avatar</span>
                            </button>
                            <button @click="logoutUser()" type="button"
                                    class="flex-1 sm:flex-none px-4 py-2.5 bg-rose-50 hover:bg-rose-100 border border-rose-200 text-rose-700 rounded-full text-xs font-bold transition flex items-center justify-center gap-1.5 cursor-pointer">
                                <svg class="w-3.5 h-3.5 text-rose-600" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15m3 0 3-3m0 0-3-3m3 3H9"/></svg>
                                <span>Keluar Akun</span>
                            </button>
                        </div>
                    </div>

                    <!-- Ringkasan Statistik Pasien -->
                    <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 pt-6">
                        <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-100">
                            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">OBAT FAVORIT</span>
                            <div class="text-xl font-black text-amber-700 mt-0.5" x-text="favorites.length + ' Item'"></div>
                            <button @click="navigate('favorit')" class="text-[11px] text-[#0055D3] font-bold hover:underline mt-1 block">Buka Favorit →</button>
                        </div>
                        <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-100">
                            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">RIWAYAT PENCARIAN</span>
                            <div class="text-xl font-black text-slate-900 mt-0.5" x-text="history.length + ' Aktivitas'"></div>
                            <button @click="navigate('riwayat')" class="text-[11px] text-[#0055D3] font-bold hover:underline mt-1 block">Lihat Riwayat →</button>
                        </div>
                        <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-100">
                            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">DATABASE RESMI</span>
                            <div class="text-xl font-black text-[#0055D3] mt-0.5" x-text="(homeData?.stats?.total_medicines || 8) + ' Molekul'"></div>
                            <button @click="navigate('pencarian')" class="text-[11px] text-[#0055D3] font-bold hover:underline mt-1 block">Katalog Obat →</button>
                        </div>
                        <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-100">
                            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">KEPATUHAN TERAPI</span>
                            <div class="text-xl font-black text-emerald-700 mt-0.5">Bijak 100%</div>
                            <span class="text-[10px] text-slate-500 mt-1 block">Terstandar Farmasi</span>
                        </div>
                    </div>'''

new_logged_profile = '''                                <div class="flex flex-wrap items-center gap-2">
                                    <h1 class="text-xl sm:text-2xl font-black text-slate-950 tracking-tight" x-text="userProfile?.name || 'Pasien MediLens'"></h1>
                                    <span class="px-2.5 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider"
                                          :class="userProfile?.role === 'admin' ? 'bg-amber-100 text-amber-900 border border-amber-300' : 'bg-blue-50 text-[#0055D3] border border-blue-200'"
                                          x-text="userProfile?.role === 'admin' ? t('profile.admin_pharmacist') : t('profile.verified_patient')"></span>
                                </div>
                                <div class="flex flex-wrap items-center gap-3 text-xs text-slate-500 font-medium">
                                    <span class="text-[#0055D3] font-bold" x-text="'@' + (userProfile?.username || 'user')"></span>
                                    <span>•</span>
                                    <span x-text="userProfile?.email || 'email@medilens.id'"></span>
                                    <span x-show="userProfile?.phone">•</span>
                                    <span x-show="userProfile?.phone" x-text="userProfile?.phone"></span>
                                </div>
                                <div class="pt-1 flex flex-wrap gap-2 text-[11px]">
                                    <span class="px-2.5 py-0.5 bg-slate-100 text-slate-700 rounded-lg font-semibold" x-text="t('profile.label_blood_type') + (userProfile?.blood_type || '-')"></span>
                                    <span class="px-2.5 py-0.5 bg-blue-50 text-[#0055D3] rounded-lg font-semibold" x-text="t('profile.label_condition') + (userProfile?.special_condition || (lang === 'en' ? 'Healthy Adult' : 'Dewasa Sehat'))"></span>
                                    <span class="px-2.5 py-0.5 bg-slate-100 text-slate-600 rounded-lg font-semibold" x-text="t('profile.label_joined') + (userProfile?.member_since || '2026')"></span>
                                </div>
                            </div>
                        </div>

                        <!-- Tombol Tindakan Akun -->
                        <div class="flex flex-wrap items-center gap-2.5 w-full sm:w-auto shrink-0">
                            <!-- Shortcut Kelola Formularium khusus Administrator -->
                            <template x-if="userProfile?.role === 'admin'">
                                <button @click="navigate('admin')" type="button"
                                        class="flex-1 sm:flex-none px-4 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold transition flex items-center justify-center gap-1.5 cursor-pointer shadow-xs">
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M10.5 6h9.75M10.5 6a1.5 1.5 0 1 1-3 0m3 0a1.5 1.5 0 1 0-3 0M3.75 6H7.5m3 12h9.75m-9.75 0a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m-3.75 0H7.5m9-6h3.75m-3.75 0a1.5 1.5 0 0 1-3 0m3 0a1.5 1.5 0 0 0-3 0m-9.75 0h9.75"/></svg>
                                    <span x-text="t('profile.btn_manage_admin')">Kelola Formularium (Admin)</span>
                                </button>
                            </template>
                            <button @click="openEditProfile()" type="button"
                                    class="flex-1 sm:flex-none px-4 py-2.5 bg-slate-100 hover:bg-slate-200 text-slate-800 rounded-full text-xs font-bold transition flex items-center justify-center gap-1.5 cursor-pointer shadow-2xs">
                                <svg class="w-3.5 h-3.5 text-slate-600" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="m16.862 4.487 1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L6.832 19.82a4.5 4.5 0 0 1-1.897 1.13l-2.685.8.8-2.685a4.5 4.5 0 0 1 1.13-1.897L16.863 4.487zm0 0L19.5 7.125"/></svg>
                                <span x-text="t('profile.btn_edit_profile_avatar')">Edit Profil & Avatar</span>
                            </button>
                            <button @click="logoutUser()" type="button"
                                    class="flex-1 sm:flex-none px-4 py-2.5 bg-rose-50 hover:bg-rose-100 border border-rose-200 text-rose-700 rounded-full text-xs font-bold transition flex items-center justify-center gap-1.5 cursor-pointer">
                                <svg class="w-3.5 h-3.5 text-rose-600" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15m3 0 3-3m0 0-3-3m3 3H9"/></svg>
                                <span x-text="t('profile.btn_logout_user')">Keluar Akun</span>
                            </button>
                        </div>
                    </div>

                    <!-- Ringkasan Statistik Pasien -->
                    <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 pt-6">
                        <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-100">
                            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block" x-text="t('profile.stat_fav_title')">OBAT FAVORIT</span>
                            <div class="text-xl font-black text-amber-700 mt-0.5" x-text="favorites.length + t('profile.stat_fav_unit')"></div>
                            <button @click="navigate('favorit')" class="text-[11px] text-[#0055D3] font-bold hover:underline mt-1 block" x-text="t('profile.stat_fav_btn')">Buka Favorit →</button>
                        </div>
                        <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-100">
                            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block" x-text="t('profile.stat_history_title')">RIWAYAT PENCARIAN</span>
                            <div class="text-xl font-black text-slate-900 mt-0.5" x-text="history.length + t('profile.stat_history_unit')"></div>
                            <button @click="navigate('riwayat')" class="text-[11px] text-[#0055D3] font-bold hover:underline mt-1 block" x-text="t('profile.stat_history_btn')">Lihat Riwayat →</button>
                        </div>
                        <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-100">
                            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block" x-text="t('profile.stat_db_title')">DATABASE RESMI</span>
                            <div class="text-xl font-black text-[#0055D3] mt-0.5" x-text="(homeData?.stats?.total_medicines || 8) + t('profile.stat_db_unit')"></div>
                            <button @click="navigate('pencarian')" class="text-[11px] text-[#0055D3] font-bold hover:underline mt-1 block" x-text="t('profile.stat_db_btn')">Katalog Obat →</button>
                        </div>
                        <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-100">
                            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block" x-text="t('profile.stat_adherence_title')">KEPATUHAN TERAPI</span>
                            <div class="text-xl font-black text-emerald-700 mt-0.5" x-text="t('profile.stat_adherence_val')">Bijak 100%</div>
                            <span class="text-[10px] text-slate-500 mt-1 block" x-text="t('profile.stat_adherence_sub')">Terstandar Farmasi</span>
                        </div>
                    </div>'''

if old_logged_profile in html:
    html = html.replace(old_logged_profile, new_logged_profile)
    print('View 10 (Logged in profile header & stats) localized.')

# Allergy & Adherence cards in profile
old_allergy_card = '''                        <!-- Card Rekam Alergi Khusus Antibiotik -->
                        <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                            <div class="flex items-center justify-between border-b border-slate-100 pb-3">
                                <div>
                                    <h3 class="font-extrabold text-base text-slate-900">Rekam Riwayat Alergi Antibiotik Pasien</h3>
                                    <p class="text-xs text-slate-500 mt-0.5">Catatan ini tersinkronisasi aman ke akun profil Anda.</p>
                                </div>
                                <span class="px-3 py-1 rounded-full text-[10px] font-bold uppercase tracking-wider"
                                      :class="allergyNotes ? 'bg-rose-50 text-rose-700 border border-rose-200' : 'bg-emerald-50 text-emerald-700 border border-emerald-200'"
                                      x-text="allergyNotes ? 'Waspada Alergi Tercatat' : 'Tidak Ada Alergi Tercatat'"></span>
                            </div>

                            <!-- Alert Box Rekomendasi Medis -->
                            <div class="p-4 bg-amber-50/70 border border-amber-200 rounded-2xl text-xs text-amber-950 space-y-1">
                                <span class="font-bold flex items-center gap-1.5 text-amber-900">
                                    <svg class="w-4 h-4 text-amber-700" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z"/></svg>
                                    Penting Sebelum Menerima Resep Dokter:
                                </span>
                                <p class="leading-relaxed">
                                    Sampaikan catatan riwayat alergi ini kepada dokter atau apoteker saat pemeriksaan klinis agar Anda tidak diresepkan golongan antibiotik sekeluarga (misalnya alergi Penisilin juga berisiko terhadap Sefalosporin).
                                </p>
                            </div>

                            <textarea x-model="allergyNotes" rows="4"
                                      placeholder="Tuliskan riwayat alergi obat Anda, misalnya: Alergi Amoxicillin (timbul bentol kemerahan dan sesak napas), hindari seluruh turunan Penisilin."
                                      class="w-full p-4 bg-[#F8FAFC] border border-slate-200 rounded-2xl text-xs text-slate-900 focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#0055D3] transition leading-relaxed"></textarea>

                            <div class="flex items-center justify-between pt-1">
                                <button @click="saveAllergyNotes()" type="button" class="px-6 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold cursor-pointer transition shadow-xs flex items-center gap-1.5">
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="m4.5 12.75 6 6 9-13.5"/></svg>
                                    <span>Simpan Catatan Alergi</span>
                                </button>
                                <span x-show="savedNotice" x-cloak class="text-xs font-bold text-emerald-700">
                                    ✓ Catatan berhasil disimpan ke profil!
                                </span>
                            </div>
                        </div>

                        <!-- Card Rekomendasi 2: Rangkuman Penggunaan Obat & Panduan Jadwal Dosis -->
                        <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                            <h3 class="font-extrabold text-base text-slate-900 border-b border-slate-100 pb-3">Pedoman Mandiri Konsumsi Antibiotik</h3>
                            <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
                                <div class="p-4 bg-blue-50/70 rounded-2xl border border-blue-200 space-y-1">
                                    <div class="w-6 h-6 rounded-full bg-[#0055D3] text-white font-bold text-xs flex items-center justify-center mb-1">1</div>
                                    <h4 class="font-bold text-slate-900">Interval Waktu 8 Jam</h4>
                                    <p class="text-slate-600 text-[11px] leading-relaxed">Aturan 3x sehari diminum setiap 8 jam (06:00, 14:00, 22:00) agar kadar bunuh kuman tetap stabil.</p>
                                </div>
                                <div class="p-4 bg-emerald-50/70 rounded-2xl border border-emerald-200 space-y-1">
                                    <div class="w-6 h-6 rounded-full bg-emerald-600 text-white font-bold text-xs flex items-center justify-center mb-1">2</div>
                                    <h4 class="font-bold text-slate-900">Habiskan Seluruh Resep</h4>
                                    <p class="text-slate-600 text-[11px] leading-relaxed">Tuntaskan seluruh paket obat meski gejala demam sudah hilang agar tidak timbul bakteri kebal.</p>
                                </div>
                                <div class="p-4 bg-rose-50/70 rounded-2xl border border-rose-200 space-y-1">
                                    <div class="w-6 h-6 rounded-full bg-rose-600 text-white font-bold text-xs flex items-center justify-center mb-1">3</div>
                                    <h4 class="font-bold text-slate-900">Waspadai Interaksi Obat</h4>
                                    <p class="text-slate-600 text-[11px] leading-relaxed">Hindari minum susu, suplemen kalsium, atau antasida bersamaan dengan antibiotik tertentu.</p>
                                </div>
                            </div>
                        </div>'''

new_allergy_card = '''                        <!-- Card Rekam Alergi Khusus Antibiotik -->
                        <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                            <div class="flex items-center justify-between border-b border-slate-100 pb-3">
                                <div>
                                    <h3 class="font-extrabold text-base text-slate-900" x-text="t('profile.allergy_card_title')">Rekam Riwayat Alergi Antibiotik Pasien</h3>
                                    <p class="text-xs text-slate-500 mt-0.5" x-text="t('profile.allergy_card_sub')">Catatan ini tersinkronisasi aman ke akun profil Anda.</p>
                                </div>
                                <span class="px-3 py-1 rounded-full text-[10px] font-bold uppercase tracking-wider"
                                      :class="allergyNotes ? 'bg-rose-50 text-rose-700 border border-rose-200' : 'bg-emerald-50 text-emerald-700 border border-emerald-200'"
                                      x-text="allergyNotes ? t('profile.allergy_badge_alert') : t('profile.allergy_badge_none')"></span>
                            </div>

                            <!-- Alert Box Rekomendasi Medis -->
                            <div class="p-4 bg-amber-50/70 border border-amber-200 rounded-2xl text-xs text-amber-950 space-y-1">
                                <span class="font-bold flex items-center gap-1.5 text-amber-900">
                                    <svg class="w-4 h-4 text-amber-700" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z"/></svg>
                                    <span x-text="t('profile.allergy_doctor_warn_title')">Penting Sebelum Menerima Resep Dokter:</span>
                                </span>
                                <p class="leading-relaxed" x-text="t('profile.allergy_doctor_warn_desc')">
                                    Sampaikan catatan riwayat alergi ini kepada dokter atau apoteker saat pemeriksaan klinis agar Anda tidak diresepkan golongan antibiotik sekeluarga (misalnya alergi Penisilin juga berisiko terhadap Sefalosporin).
                                </p>
                            </div>

                            <textarea x-model="allergyNotes" rows="4"
                                      :placeholder="t('profile.allergy_textarea_placeholder')"
                                      class="w-full p-4 bg-[#F8FAFC] border border-slate-200 rounded-2xl text-xs text-slate-900 focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#0055D3] transition leading-relaxed"></textarea>

                            <div class="flex items-center justify-between pt-1">
                                <button @click="saveAllergyNotes()" type="button" class="px-6 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold cursor-pointer transition shadow-xs flex items-center gap-1.5">
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="m4.5 12.75 6 6 9-13.5"/></svg>
                                    <span x-text="t('profile.allergy_btn_save')">Simpan Catatan Alergi</span>
                                </button>
                                <span x-show="savedNotice" x-cloak class="text-xs font-bold text-emerald-700" x-text="t('profile.allergy_saved_toast')">
                                    ✓ Catatan berhasil disimpan ke profil!
                                </span>
                            </div>
                        </div>

                        <!-- Card Rekomendasi 2: Rangkuman Penggunaan Obat & Panduan Jadwal Dosis -->
                        <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                            <h3 class="font-extrabold text-base text-slate-900 border-b border-slate-100 pb-3" x-text="t('profile.adherence_card_title')">Pedoman Mandiri Konsumsi Antibiotik</h3>
                            <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
                                <div class="p-4 bg-blue-50/70 rounded-2xl border border-blue-200 space-y-1">
                                    <div class="w-6 h-6 rounded-full bg-[#0055D3] text-white font-bold text-xs flex items-center justify-center mb-1">1</div>
                                    <h4 class="font-bold text-slate-900" x-text="t('profile.adherence_rule1_title')">Interval Waktu 8 Jam</h4>
                                    <p class="text-slate-600 text-[11px] leading-relaxed" x-text="t('profile.adherence_rule1_desc')">Aturan 3x sehari diminum setiap 8 jam (06:00, 14:00, 22:00) agar kadar bunuh kuman tetap stabil.</p>
                                </div>
                                <div class="p-4 bg-emerald-50/70 rounded-2xl border border-emerald-200 space-y-1">
                                    <div class="w-6 h-6 rounded-full bg-emerald-600 text-white font-bold text-xs flex items-center justify-center mb-1">2</div>
                                    <h4 class="font-bold text-slate-900" x-text="t('profile.adherence_rule2_title')">Habiskan Seluruh Resep</h4>
                                    <p class="text-slate-600 text-[11px] leading-relaxed" x-text="t('profile.adherence_rule2_desc')">Tuntaskan seluruh paket obat meski gejala demam sudah hilang agar tidak timbul bakteri kebal.</p>
                                </div>
                                <div class="p-4 bg-rose-50/70 rounded-2xl border border-rose-200 space-y-1">
                                    <div class="w-6 h-6 rounded-full bg-rose-600 text-white font-bold text-xs flex items-center justify-center mb-1">3</div>
                                    <h4 class="font-bold text-slate-900" x-text="t('profile.adherence_rule3_title')">Waspadai Interaksi Obat</h4>
                                    <p class="text-slate-600 text-[11px] leading-relaxed" x-text="t('profile.adherence_rule3_desc')">Hindari minum susu, suplemen kalsium, atau antasida bersamaan dengan antibiotik tertentu.</p>
                                </div>
                            </div>
                        </div>'''

if old_allergy_card in html:
    html = html.replace(old_allergy_card, new_allergy_card)
    print('View 10 (Profile allergy & adherence cards) localized.')

# Assert Rule R-02 (0 em-dashes)
assert html.count('\u2014') == 0, 'Em-dash introduced in index.html!'

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('frontend/index.html successfully updated and verified!')
