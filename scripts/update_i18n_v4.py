import re

with open('frontend/js/i18n.js', 'r', encoding='utf-8') as f:
    text = f.read()

id_additions = {
    'profile': {
        'choose_avatar': 'Pilih Foto Profil Pasien:',
        'upload_own_photo': 'Unggah Foto Sendiri',
        'uploading': 'Mengunggah...',
        'custom_photo_selected': 'Foto Sendiri Terpilih',
        'custom_photo_desc': 'Foto kustom akan digunakan untuk profil Anda',
        'cancel': 'Batal',
        'fullname_label': 'Nama Lengkap *',
        'fullname_placeholder': 'Contoh: Siti Rahma',
        'username_label': 'Nama Pengguna *',
        'username_placeholder': 'Contoh: sitirahma',
        'email_label': 'Email *',
        'email_placeholder': 'siti@email.com',
        'phone_label': 'No. Telepon / WA',
        'phone_placeholder': '081234567890',
        'blood_type_label': 'Golongan Darah',
        'blood_type_unknown': 'Belum Cek / Belum Tahu',
        'condition_label': 'Kondisi Fisiologis',
        'condition_healthy': 'Dewasa Sehat',
        'condition_pregnant': 'Ibu Hamil (Trimester 1, 2, 3)',
        'condition_breastfeeding': 'Ibu Menyusui',
        'condition_elderly': 'Lansia (>65 Tahun)',
        'condition_kidney': 'Riwayat Gangguan Ginjal',
        'allergy_label': 'Riwayat Alergi Obat (Bila Ada)',
        'allergy_placeholder': 'Contoh: Alergi Amoxicillin, Penisilin',
        'password_label': 'Kata Sandi (Min 6) *',
        'password_placeholder': 'Min 6 karakter...',
        'confirm_password_label': 'Konfirmasi Sandi *',
        'confirm_password_placeholder': 'Ulangi sandi...',
        'btn_register': 'Daftarkan Akun Pasien',
        'btn_register_loading': 'Mendaftarkan Akun...',
        'has_account': 'Sudah memiliki akun?',
        'link_login_action': 'Masuk ke Akun Anda →',
        'verified_patient': 'Pasien Terverifikasi',
        'admin_pharmacist': 'Apoteker Administrator',
        'label_blood_type': 'Gol. Darah: ',
        'label_condition': 'Kondisi: ',
        'label_joined': 'Bergabung: ',
        'btn_manage_admin': 'Kelola Formularium (Admin)',
        'btn_edit_profile_avatar': 'Edit Profil & Avatar',
        'btn_logout_user': 'Keluar Akun',
        'stat_fav_title': 'OBAT FAVORIT',
        'stat_fav_unit': ' Item',
        'stat_fav_btn': 'Buka Favorit →',
        'stat_history_title': 'RIWAYAT PENCARIAN',
        'stat_history_unit': ' Aktivitas',
        'stat_history_btn': 'Lihat Riwayat →',
        'stat_db_title': 'DATABASE RESMI',
        'stat_db_unit': ' Molekul',
        'stat_db_btn': 'Katalog Obat →',
        'stat_adherence_title': 'KEPATUHAN TERAPI',
        'stat_adherence_val': 'Bijak 100%',
        'stat_adherence_sub': 'Terstandar Farmasi',
        'allergy_card_title': 'Rekam Riwayat Alergi Antibiotik Pasien',
        'allergy_card_sub': 'Catatan ini tersinkronisasi aman ke akun profil Anda.',
        'allergy_badge_alert': 'Waspada Alergi Tercatat',
        'allergy_badge_none': 'Tidak Ada Alergi Tercatat',
        'allergy_doctor_warn_title': 'Penting Sebelum Menerima Resep Dokter:',
        'allergy_doctor_warn_desc': 'Sampaikan catatan riwayat alergi ini kepada dokter atau apoteker saat pemeriksaan klinis agar Anda tidak diresepkan golongan antibiotik sekeluarga (misalnya alergi Penisilin juga berisiko terhadap Sefalosporin).',
        'allergy_textarea_placeholder': 'Tuliskan riwayat alergi obat Anda, misalnya: Alergi Amoxicillin (timbul bentol kemerahan dan sesak napas), hindari seluruh turunan Penisilin.',
        'allergy_btn_save': 'Simpan Catatan Alergi',
        'allergy_saved_toast': '✓ Catatan berhasil disimpan ke profil!',
        'adherence_card_title': 'Pedoman Mandiri Konsumsi Antibiotik',
        'adherence_rule1_title': 'Interval Waktu 8 Jam',
        'adherence_rule1_desc': 'Aturan 3x sehari diminum setiap 8 jam (06:00, 14:00, 22:00) agar kadar bunuh kuman tetap stabil.',
        'adherence_rule2_title': 'Habiskan Seluruh Resep',
        'adherence_rule2_desc': 'Tuntaskan seluruh paket obat meski gejala demam sudah hilang agar tidak timbul bakteri kebal.',
        'adherence_rule3_title': 'Waspadai Interaksi Obat',
        'adherence_rule3_desc': 'Hindari minum susu, suplemen kalsium, atau antasida bersamaan dengan antibiotik tertentu.'
    },
    'catalog': {
        'filter_reset': 'Bersihkan Semua Kategori',
        'bpom_box_title': 'Regulasi Obat Keras (BPOM)',
        'bpom_box_desc': 'Seluruh antibiotik bertanda lingkaran merah huruf K wajib ditebus dengan resep dokter resmi. Penggunaan tanpa indikasi tepat memicu resistensi bakteri.'
    },
    'consultation': {
        'emergency_title': 'Peringatan Klinis Darurat:',
        'emergency_desc': 'Bila Anda mengalami gejala anafilaksis akut seperti sesak napas berat, pembengkakan bibir/tenggorokan, atau pusing hebat setelah minum antibiotik, jangan menunggu balasan tiket. Segera kunjungi Instalasi Gawat Darurat (IGD) rumah sakit terdekat.',
        'loading_history': 'Memuat riwayat konsultasi Anda...',
        'btn_new_question': 'Kirim Pertanyaan Baru Sekarang →'
    },
    'education_pages': {
        'mod1_badge': 'Modul Farmakologi Dasar',
        'mod1_title': 'Pengertian dan Fungsi Antibiotik',
        'mod1_desc': 'Dasar ilmiah dan mekanisme molekuler antibiotik dalam melumpuhkan infeksi bakteri.',
        'mod1_next': 'Lanjut: Aturan Penggunaan Benar →',
        'mod2_badge': 'Pedoman Kepatuhan Klinis',
        'mod2_title': 'Aturan Penggunaan Antibiotik yang Benar',
        'mod2_desc': 'Panduan praktis jadwal waktu dosis, bahaya penghentian mandiri, dan pantangan makanan.',
        'mod2_next': 'Lanjut: Resistensi Antibiotik →',
        'mod3_badge': 'Ancaman Global Farmasi',
        'mod3_title': 'Resistensi Antibiotik (AMR)',
        'mod3_desc': 'Krisis superbug, mekanisme mutasi genetik kuman, dan peran masyarakat dalam pencegahan.',
        'mod3_next': 'Lanjut: Bentuk Sediaan Obat →',
        'mod4_badge': 'Katalog Farmasetika',
        'mod4_title': '6 Bentuk Sediaan Antibiotik',
        'mod4_desc': 'Spesifikasi teknis, rute pemberian, tips penyimpanan, dan contoh sediaan farmasi.',
        'mod4_next': 'Buka Katalog Pencarian Terfilter →',
        'dosage_no_prefix': 'SEDIAAN NO. ',
        'dosage_route_label': 'Rute & Cara Pemberian:',
        'dosage_storage_label': 'Penyimpanan Khusus:',
        'dosage_examples_label': 'Contoh Sediaan Terdaftar:',
        'dosage_filter_btn': 'Saring Obat Sediaan Ini →'
    }
}

en_additions = {
    'profile': {
        'choose_avatar': 'Choose Patient Profile Photo:',
        'upload_own_photo': 'Upload Your Own Photo',
        'uploading': 'Uploading...',
        'custom_photo_selected': 'Custom Photo Selected',
        'custom_photo_desc': 'Custom photo will be used for your profile',
        'cancel': 'Cancel',
        'fullname_label': 'Full Name *',
        'fullname_placeholder': 'Example: Jane Doe',
        'username_label': 'Username *',
        'username_placeholder': 'Example: janedoe',
        'email_label': 'Email Address *',
        'email_placeholder': 'jane@email.com',
        'phone_label': 'Phone / WhatsApp',
        'phone_placeholder': '081234567890',
        'blood_type_label': 'Blood Type',
        'blood_type_unknown': 'Not Checked / Unknown',
        'condition_label': 'Physiological Condition',
        'condition_healthy': 'Healthy Adult',
        'condition_pregnant': 'Pregnant Woman (Trimester 1, 2, 3)',
        'condition_breastfeeding': 'Breastfeeding Mother',
        'condition_elderly': 'Elderly (>65 Years)',
        'condition_kidney': 'History of Renal Impairment',
        'allergy_label': 'Drug Allergy History (If Any)',
        'allergy_placeholder': 'Example: Amoxicillin, Penicillin allergy',
        'password_label': 'Password (Min 6) *',
        'password_placeholder': 'Min 6 characters...',
        'confirm_password_label': 'Confirm Password *',
        'confirm_password_placeholder': 'Repeat password...',
        'btn_register': 'Register Patient Account',
        'btn_register_loading': 'Registering Account...',
        'has_account': 'Already have an account?',
        'link_login_action': 'Sign In to Your Account →',
        'verified_patient': 'Verified Patient',
        'admin_pharmacist': 'Pharmacist Administrator',
        'label_blood_type': 'Blood Type: ',
        'label_condition': 'Condition: ',
        'label_joined': 'Joined: ',
        'btn_manage_admin': 'Manage Formulary (Admin)',
        'btn_edit_profile_avatar': 'Edit Profile & Avatar',
        'btn_logout_user': 'Sign Out',
        'stat_fav_title': 'FAVORITE DRUGS',
        'stat_fav_unit': ' Items',
        'stat_fav_btn': 'Open Favorites →',
        'stat_history_title': 'SEARCH HISTORY',
        'stat_history_unit': ' Activities',
        'stat_history_btn': 'View History →',
        'stat_db_title': 'OFFICIAL DATABASE',
        'stat_db_unit': ' Molecules',
        'stat_db_btn': 'Drug Catalog →',
        'stat_adherence_title': 'THERAPY ADHERENCE',
        'stat_adherence_val': '100% Rational',
        'stat_adherence_sub': 'Pharmacy Standardized',
        'allergy_card_title': 'Patient Antibiotic Allergy Medical Record',
        'allergy_card_sub': 'This record synchronizes securely with your MediLens profile.',
        'allergy_badge_alert': 'Recorded Allergy Alert',
        'allergy_badge_none': 'No Recorded Allergies',
        'allergy_doctor_warn_title': 'Important Before Receiving a Doctor\'s Prescription:',
        'allergy_doctor_warn_desc': 'Inform your doctor or pharmacist of this allergy history during examination so cross-reactive antibiotic classes (such as Penicillins and Cephalosporins) are avoided.',
        'allergy_textarea_placeholder': 'Record your drug allergy history, for example: Amoxicillin allergy (red hives and shortness of breath), avoid all Penicillin derivatives.',
        'allergy_btn_save': 'Save Allergy Record',
        'allergy_saved_toast': '✓ Note successfully saved to your profile!',
        'adherence_card_title': 'Self-Care Guidelines for Antibiotic Use',
        'adherence_rule1_title': '8-Hour Dosing Intervals',
        'adherence_rule1_desc': 'A 3x daily regimen must be taken every 8 hours (06:00, 14:00, 22:00) to keep drug concentration above the bactericidal threshold.',
        'adherence_rule2_title': 'Finish the Full Prescription',
        'adherence_rule2_desc': 'Complete the entire course of medication even if fever has abated to prevent resistant bacterial strains.',
        'adherence_rule3_title': 'Mind Drug Interactions',
        'adherence_rule3_desc': 'Avoid taking milk, calcium supplements, or antacids simultaneously with certain antibiotics.'
    },
    'catalog': {
        'filter_reset': 'Reset All Categories',
        'bpom_box_title': 'Prescription Only Regulation (BPOM)',
        'bpom_box_desc': 'All antibiotics marked with a red circle and letter K require a valid doctor\'s prescription. Use without appropriate indication promotes bacterial resistance.'
    },
    'consultation': {
        'emergency_title': 'Emergency Clinical Warning:',
        'emergency_desc': 'If you experience acute anaphylactic symptoms such as severe shortness of breath, lip or throat swelling, or severe dizziness after taking an antibiotic, do not wait for a ticket response. Immediately visit the nearest emergency room (ER).',
        'loading_history': 'Loading your consultation history...',
        'btn_new_question': 'Submit a New Question Now →'
    },
    'education_pages': {
        'mod1_badge': 'Basic Pharmacology Module',
        'mod1_title': 'Understanding Antibiotics & Their Functions',
        'mod1_desc': 'Scientific fundamentals and molecular mechanisms of antibiotics in fighting bacterial infections.',
        'mod1_next': 'Next: Proper Usage Rules →',
        'mod2_badge': 'Clinical Compliance Guidelines',
        'mod2_title': 'Proper Rules for Antibiotic Use',
        'mod2_desc': 'Practical guide to dosing intervals, the dangers of early cessation, and food interactions.',
        'mod2_next': 'Next: Antibiotic Resistance →',
        'mod3_badge': 'Global Health Threat',
        'mod3_title': 'Antimicrobial Resistance (AMR)',
        'mod3_desc': 'The superbug crisis, bacterial genetic mutation mechanisms, and community roles in prevention.',
        'mod3_next': 'Next: 6 Dosage Forms →',
        'mod4_badge': 'Pharmaceutical Catalog',
        'mod4_title': '6 Antibiotic Dosage Forms',
        'mod4_desc': 'Technical specifications, routes of administration, storage tips, and examples.',
        'mod4_next': 'Open Filtered Search Catalog →',
        'dosage_no_prefix': 'DOSAGE FORM NO. ',
        'dosage_route_label': 'Route & Administration:',
        'dosage_storage_label': 'Special Storage:',
        'dosage_examples_label': 'Registered Form Examples:',
        'dosage_filter_btn': 'Filter Drugs in this Form →'
    }
}

# For each section in id:
for sec, kvs in id_additions.items():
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

dosage_forms_data_str = '''            dosage_forms_data: {
                tablet: {
                    name: 'Tablet',
                    badge: 'Compressed Solid',
                    definition: 'Solid compressed oral dosage form created through mechanical compression, formed as flattened or cylindrical discs. The most common antibiotic dosage form for adults due to superior chemical stability and precise dosing.',
                    administration_guide: 'Swallow whole with a full glass of water. Do not crush, chew, or split unless specifically scored by the manufacturer.',
                    storage_tips: 'Store in a dry place below 30°C, away from direct sunlight and high ambient humidity.',
                    common_examples: ['Amoxicillin Tablet 500mg', 'Ciprofloxacin Tablet 500mg', 'Cefixime Tablet 200mg']
                },
                kapsul: {
                    name: 'Capsule',
                    badge: 'Gelatin Shell',
                    definition: 'Enclosed solid dosage form encapsulated in a digestible gelatin shell holding powdered or micro-pelletized antibiotic active ingredients. Shields sensitive compounds from gastric acid degradation.',
                    administration_guide: 'Take with adequate drinking water while standing or sitting upright. Do not open or empty the capsule shell contents unless explicitly instructed by a physician.',
                    storage_tips: 'Keep in a tightly closed airtight container in a dry environment to avoid shell softening.',
                    common_examples: ['Amoxicillin Capsule 500mg', 'Cefadroxil Capsule 500mg', 'Doxycycline Capsule 100mg']
                },
                sirup: {
                    name: 'Oral Syrup',
                    badge: 'Homogeneous Liquid',
                    definition: 'Concentrated pleasant-tasting aqueous solution containing fully dissolved antibiotic active substances. Specially formulated for pediatric and geriatric patients who have difficulty swallowing tablets.',
                    administration_guide: 'Always measure dosage with a calibrated pharmaceutical measuring spoon or oral syringe. Never use standard non-calibrated kitchen tablespoons.',
                    storage_tips: 'Store tightly capped at room temperature (15-25°C). Avoid freezing and direct heat.',
                    common_examples: ['Erythromycin Syrup 200mg/5ml', 'Ampicillin Syrup 125mg/5ml']
                },
                suspensi: {
                    name: 'Dry Suspension',
                    badge: 'Dry Powder for Reconstitution',
                    definition: 'Dry micro-granule powder formulated for reconstitution with boiled room-temperature water before the first administration. Required for beta-lactams susceptible to rapid aqueous hydrolysis.',
                    administration_guide: 'Shake bottle vigorously before each administration. Mark the date and discard any remaining unused liquid 7 to 14 days after water reconstitution.',
                    storage_tips: 'Store reconstituted liquid in a refrigerator (2-8°C) or cool room according to the product label. Do not freeze.',
                    common_examples: ['Cefixime Dry Syrup 100mg/5ml', 'Amoxicillin Dry Syrup 125mg/5ml']
                },
                injeksi: {
                    name: 'Sterile Injection',
                    badge: 'Sterile Parenteral',
                    definition: 'Sterile solution or freeze-dried lyophilized powder intended for direct administration via intravenous (IV) or intramuscular (IM) routes. Provides 100% immediate systemic bioavailability for severe hospital infections.',
                    administration_guide: 'Administered strictly by certified medical personnel (nurses/physicians) using hospital aseptic injection technique.',
                    storage_tips: 'Store in temperature-monitored pharmaceutical cold storage (2-8°C) or protected from light below 25°C.',
                    common_examples: ['Ceftriaxone Injection 1g Vial', 'Gentamicin IV/IM 80mg Ampoule', 'Meropenem Infusion 1g']
                },
                salep: {
                    name: 'Topical Ointment / Cream',
                    badge: 'Topical Semisolid',
                    definition: 'Semisolid dermatological or ophthalmic preparation formulated with lipid or water-in-oil emulsion bases for localized skin, mucosal, or eye surface bacterial infections.',
                    administration_guide: 'Cleanse and gently dry the affected lesion before applying a thin, uniform coating. Wash hands thoroughly before and after use. For external use only.',
                    storage_tips: 'Store in a cool dry place below 30°C. Keep tube cap tightly secured after each application.',
                    common_examples: ['Chloramphenicol Eye Ointment 1%', 'Gentamicin Skin Cream 0.1%', 'Neomycin Ointment']
                }
            },\n'''

# Find general: { inside en block and insert dosage_forms_data before it
en_pos = text.find('en: {')
general_pos = text.find('general: {', en_pos)
if general_pos != -1:
    text = text[:general_pos] + dosage_forms_data_str + text[general_pos:]

assert text.count('\u2014') == 0, 'Em-dash introduced!'

with open('frontend/js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(text)

with open('backend/public/js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated frontend/js/i18n.js and backend/public/js/i18n.js successfully!')
