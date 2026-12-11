import re

with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Edit Profile Modal
html = html.replace('<h2 class="text-lg font-black text-slate-950">Perbarui Profil & Data Medis</h2>',
                    '<h2 class="text-lg font-black text-slate-950" x-text="lang === \'en\' ? \'Update Profile & Medical Data\' : \'Perbarui Profil & Data Medis\'">Perbarui Profil & Data Medis</h2>')

html = html.replace('<p class="text-xs text-slate-500">Sesuaikan data diri, avatar, dan rekam kesehatan Anda.</p>',
                    '<p class="text-xs text-slate-500" x-text="lang === \'en\' ? \'Customize your personal details, avatar, and health records.\' : \'Sesuaikan data diri, avatar, dan rekam kesehatan Anda.\'">Sesuaikan data diri, avatar, dan rekam kesehatan Anda.</p>')

html = html.replace('<span x-text="editProfileForm.loading ? \'Menyimpan...\' : \'Simpan Perubahan\'"></span>',
                    '<span x-text="editProfileForm.loading ? (lang === \'en\' ? \'Saving...\' : \'Menyimpan...\') : (lang === \'en\' ? \'Save Changes\' : \'Simpan Perubahan\')"></span>')

# 2. Forgot Password Modal
html = html.replace('<h2 class="text-lg font-black text-slate-950">Atur Ulang Kata Sandi</h2>',
                    '<h2 class="text-lg font-black text-slate-950" x-text="lang === \'en\' ? \'Reset Account Password\' : \'Atur Ulang Kata Sandi\'">Atur Ulang Kata Sandi</h2>')

html = html.replace('<p class="text-xs text-slate-500">Masukkan username atau email terdaftar dan kata sandi baru Anda.</p>',
                    '<p class="text-xs text-slate-500" x-text="lang === \'en\' ? \'Enter your registered username/email and choose a new password.\' : \'Masukkan username atau email terdaftar dan kata sandi baru Anda.\'">Masukkan username atau email terdaftar dan kata sandi baru Anda.</p>')

html = html.replace('<label class="block font-bold text-slate-700">Nama Pengguna atau Email Terdaftar *</label>',
                    '<label class="block font-bold text-slate-700" x-text="lang === \'en\' ? \'Registered Username or Email *\' : \'Nama Pengguna atau Email Terdaftar *\'">Nama Pengguna atau Email Terdaftar *</label>')

html = html.replace('placeholder="Contoh: sitirahma atau siti@email.com"',
                    ':placeholder="lang === \'en\' ? \'Example: janedoe or jane@email.com\' : \'Contoh: sitirahma atau siti@email.com\'"')

html = html.replace('<label class="block font-bold text-slate-700">Kata Sandi Baru (Min 6 Karakter) *</label>',
                    '<label class="block font-bold text-slate-700" x-text="lang === \'en\' ? \'New Password (Min 6 Characters) *\' : \'Kata Sandi Baru (Min 6 Karakter) *\'">Kata Sandi Baru (Min 6 Karakter) *</label>')

html = html.replace('placeholder="Minimal 6 karakter baru..."',
                    ':placeholder="lang === \'en\' ? \'Min 6 new characters...\' : \'Minimal 6 karakter baru...\'"')

html = html.replace('<label class="block font-bold text-slate-700">Konfirmasi Kata Sandi Baru *</label>',
                    '<label class="block font-bold text-slate-700" x-text="lang === \'en\' ? \'Confirm New Password *\' : \'Konfirmasi Kata Sandi Baru *\'">Konfirmasi Kata Sandi Baru *</label>')

html = html.replace('placeholder="Ulangi kata sandi baru..."',
                    ':placeholder="lang === \'en\' ? \'Repeat new password...\' : \'Ulangi kata sandi baru...\'"')

html = html.replace('<span x-text="userForgotPasswordForm.loading ? \'Menyimpan...\' : \'Perbarui Kata Sandi\'"></span>',
                    '<span x-text="userForgotPasswordForm.loading ? (lang === \'en\' ? \'Saving...\' : \'Menyimpan...\') : (lang === \'en\' ? \'Update Password\' : \'Perbarui Kata Sandi\')"></span>')

assert html.count('\u2014') == 0, 'Em-dash introduced in index.html!'

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Modals successfully patched!')
