import re

with open('frontend/js/i18n.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Keys to add to ID
id_additions = {
    'home': {
        'btn_read_module_1': 'Buka Materi Modul 1 →',
        'btn_read_module_2': 'Buka Materi Modul 2 →',
        'btn_read_module_3': 'Buka Materi Modul 3 →',
        'btn_read_module_4': 'Buka Materi Modul 4 →',
        'btn_view_catalog': 'Buka Katalog Lengkap →',
        'btn_view_dosage_guide': 'Lihat Panduan Sediaan Lengkap →',
    },
    'catalog': {
        'badge': 'Direktori Farmasi Resmi',
        'tab_all': 'Semua Katalog',
        'tab_tablet': 'Tablet & Kaplet',
        'tab_capsule': 'Kapsul Gelatin',
        'tab_syrup': 'Sirup Pediatrik',
        'tab_suspension': 'Suspensi Kering',
        'tab_ointment': 'Salep & Krim Kulit',
        'tab_injection': 'Injeksi Faskes',
        'tab_popular': 'Paling Sering Diresepkan',
        'filter_anatomy': 'Filter Anatomi Tubuh',
        'show_all': 'Tampilkan Semua Obat',
        'dosage_forms_label': 'Bentuk Sediaan:',
        'indications_label': 'Indikasi Terapi:',
        'btn_more_products': 'Lihat Produk Lainnya',
    },
    'favorites': {
        'badge': 'Koleksi Pribadi',
    },
    'history': {
        'badge': 'Aktivitas Sesi',
    },
    'profile': {
        'login_title': 'Selamat Datang di MediLens',
        'signup_title': 'Daftar Akun Baru',
        'login_desc': 'Silakan masuk untuk mengakses profil kesehatan pasien atau panel manajemen apoteker.',
        'input_password_placeholder': 'Masukkan kata sandi...',
        'btn_login_loading': 'Memverifikasi...',
        'no_account': 'Belum memiliki akun?',
        'link_signup': 'Daftar Akun Baru →',
        'hero_1': 'Kenali',
        'hero_2': 'Obat,',
        'hero_3': 'Pahami',
        'hero_4': 'Manfaatnya.',
        'consultation_badge': 'Konsultasi Resmi',
    },
    'modal': {
        'dosage_guide_label': 'Pedoman Dosis Acuan:',
        'contraindications_label': 'Kontraindikasi:',
    },
    'footer': {
        'disclaimer': 'Pemberitahuan Medis: Informasi ini murni untuk edukasi literasi farmasi dan bukan pengganti diagnosis dokter.',
    }
}

# Keys to add to EN
en_additions = {
    'home': {
        'btn_read_module_1': 'Open Module 1 Material →',
        'btn_read_module_2': 'Open Module 2 Material →',
        'btn_read_module_3': 'Open Module 3 Material →',
        'btn_read_module_4': 'Open Module 4 Material →',
        'btn_view_catalog': 'Open Full Catalog →',
        'btn_view_dosage_guide': 'View Full Dosage Guide →',
    },
    'catalog': {
        'badge': 'Official Pharmacy Directory',
        'tab_all': 'All Catalog',
        'tab_tablet': 'Tablets & Caplets',
        'tab_capsule': 'Gelatin Capsules',
        'tab_syrup': 'Pediatric Syrup',
        'tab_suspension': 'Dry Suspension',
        'tab_ointment': 'Ointment & Cream',
        'tab_injection': 'Clinical Injection',
        'tab_popular': 'Most Prescribed',
        'filter_anatomy': 'Body Anatomy Filter',
        'show_all': 'Show All Medicines',
        'dosage_forms_label': 'Dosage Forms:',
        'indications_label': 'Therapeutic Indications:',
        'btn_more_products': 'View More Products',
    },
    'favorites': {
        'badge': 'Personal Collection',
    },
    'history': {
        'badge': 'Session Activity',
    },
    'profile': {
        'login_title': 'Welcome to MediLens',
        'signup_title': 'Register New Account',
        'login_desc': 'Please sign in to access your patient health profile or pharmacist management desk.',
        'input_password_placeholder': 'Enter your password...',
        'btn_login_loading': 'Verifying...',
        'no_account': 'Don\'t have an account yet?',
        'link_signup': 'Register New Account →',
        'hero_1': 'Know',
        'hero_2': 'Medicine,',
        'hero_3': 'Understand',
        'hero_4': 'Benefits.',
        'consultation_badge': 'Official Consultation',
    },
    'modal': {
        'dosage_guide_label': 'Reference Dosage Guide:',
        'contraindications_label': 'Contraindications:',
    },
    'footer': {
        'disclaimer': 'Medical Notice: This information is strictly for pharmacy literacy education and is not a substitute for professional medical advice.',
    }
}

# We can insert these additions into text
# Let's inspect how id and en blocks are structured
# id: { ... }, en: { ... }

# For each section in id:
for sec, kvs in id_additions.items():
    # Find `sec: {` within id block
    pattern = r'(id:\s*\{.*?' + sec + r':\s*\{)(.*?)(\n\s*\},)'
    def replacer(m):
        prefix = m.group(1)
        body = m.group(2)
        suffix = m.group(3)
        entries = []
        for k, v in kvs.items():
            escaped_v = v.replace("'", "\\'")
            entries.append(f"                {k}: '{escaped_v}'")
        new_body = body + ',\n' + ',\n'.join(entries)
        return prefix + new_body + suffix
    text = re.sub(pattern, replacer, text, count=1, flags=re.DOTALL)

# For each section in en:
for sec, kvs in en_additions.items():
    # Find `sec: {` within en block
    pattern = r'(en:\s*\{.*?' + sec + r':\s*\{)(.*?)(\n\s*\},)'
    def replacer_en(m):
        prefix = m.group(1)
        body = m.group(2)
        suffix = m.group(3)
        entries = []
        for k, v in kvs.items():
            escaped_v = v.replace("'", "\\'")
            entries.append(f"                {k}: '{escaped_v}'")
        new_body = body + ',\n' + ',\n'.join(entries)
        return prefix + new_body + suffix
    text = re.sub(pattern, replacer_en, text, count=1, flags=re.DOTALL)

with open('frontend/js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated i18n.js successfully!')
