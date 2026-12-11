import subprocess, json

node_script = """
const path = require('path');
const i18n = require(path.resolve(__dirname, '../frontend/js/i18n.js'));
const id = i18n.I18N.id;
const en = i18n.I18N.en;

function checkKey(pathStr) {
    const parts = pathStr.split('.');
    let curId = id;
    let curEn = en;
    for (const p of parts) {
        if (!curId || curId[p] === undefined) return { exists: false, lang: 'id', path: pathStr };
        if (!curEn || curEn[p] === undefined) return { exists: false, lang: 'en', path: pathStr };
        curId = curId[p];
        curEn = curEn[p];
    }
    return { exists: true, path: pathStr, val_id: curId, val_en: curEn };
}

const requiredKeys = [
    'home.hero_badge',
    'home.hero_title_1',
    'home.hero_title_accent',
    'home.hero_desc',
    'home.search_placeholder',
    'home.search_btn',
    'home.popular_search',
    'home.indicator_title',
    'home.indicator_1_title',
    'home.indicator_1_desc',
    'home.indicator_2_title',
    'home.indicator_2_desc',
    'home.indicator_3_title',
    'home.indicator_3_desc',
    'home.modules_badge',
    'home.modules_title',
    'home.modules_sub',
    'home.modules_select',
    'home.mod_1_title',
    'home.mod_1_desc',
    'home.mod_2_title',
    'home.mod_2_desc',
    'home.mod_3_title',
    'home.mod_3_desc',
    'home.mod_4_title',
    'home.mod_4_desc',
    'home.btn_read_module_1',
    'home.btn_read_module_2',
    'home.btn_read_module_3',
    'home.btn_read_module_4',
    'home.featured_badge',
    'home.featured_title',
    'home.featured_desc',
    'home.btn_view_catalog',
    'home.dosage_badge',
    'home.dosage_section_title',
    'home.dosage_section_sub',
    'home.btn_view_dosage_guide',
    'catalog.badge',
    'catalog.title',
    'catalog.subtitle',
    'catalog.reset_btn',
    'catalog.tab_all',
    'catalog.tab_tablet',
    'catalog.tab_capsule',
    'catalog.tab_syrup',
    'catalog.tab_suspension',
    'catalog.tab_ointment',
    'catalog.tab_injection',
    'catalog.tab_popular',
    'catalog.filter_anatomy',
    'catalog.filter_organ_title',
    'catalog.filter_organ_sub',
    'catalog.filter_class_label',
    'catalog.filter_all_classes',
    'catalog.search_placeholder',
    'catalog.found_prefix',
    'catalog.no_results',
    'catalog.no_results_sub',
    'catalog.show_all',
    'catalog.dosage_forms_label',
    'catalog.indications_label',
    'catalog.btn_read_monograph',
    'catalog.btn_more_products',
    'favorites.badge',
    'favorites.title',
    'favorites.subtitle',
    'favorites.empty_title',
    'favorites.empty_desc',
    'favorites.btn_explore',
    'history.badge',
    'history.title',
    'history.btn_clear',
    'history.empty_title',
    'history.empty_desc',
    'profile.portal_badge',
    'profile.tab_login',
    'profile.tab_signup',
    'profile.login_title',
    'profile.signup_title',
    'profile.login_desc',
    'profile.signup_desc',
    'profile.input_login_label',
    'profile.input_login_placeholder',
    'profile.input_password_label',
    'profile.input_password_placeholder',
    'profile.remember_me',
    'profile.forgot_password',
    'profile.btn_login',
    'profile.btn_login_loading',
    'profile.no_account',
    'profile.link_signup',
    'profile.hero_1',
    'profile.hero_2',
    'profile.hero_3',
    'profile.hero_4',
    'profile.portal_desc',
    'profile.consultation_badge',
    'profile.consultation_card_title',
    'profile.consultation_card_desc',
    'profile.btn_open_consultation',
    'modal.prescription_badge',
    'modal.dosage_forms_label',
    'modal.tab_indications',
    'modal.tab_mechanism',
    'modal.tab_dosage',
    'modal.dosage_guide_label',
    'modal.tab_precautions',
    'modal.contraindications_label',
    'modal.tab_side_effects',
    'modal.btn_close',
    'footer.desc',
    'footer.slogan',
    'footer.nav_title',
    'footer.edu_title',
    'footer.rights',
    'footer.disclaimer'
];

const results = requiredKeys.map(checkKey);
const missing = results.filter(r => !r.exists);
console.log('Checked', requiredKeys.length, 'keys. Missing:', missing.length);
if (missing.length > 0) {
    console.log('Missing keys:', missing);
}
"""

with open('scripts/check_keys.js', 'w', encoding='utf-8') as f:
    f.write(node_script)

res = subprocess.run(['node', 'scripts/check_keys.js'], capture_output=True, text=True, check=True)
print(res.stdout)
