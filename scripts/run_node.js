
const path = require('path');
const i18n = require(path.resolve(__dirname, '../frontend/js/i18n.js'));
const id = i18n.I18N.id;
const en = i18n.I18N.en;

console.log(JSON.stringify({
    id_sections: Object.keys(id),
    en_sections: Object.keys(en),
    details: Object.keys(id).reduce((acc, sec) => {
        if (typeof id[sec] === 'object' && id[sec] !== null) {
            acc[sec] = {
                id_keys: Object.keys(id[sec]),
                en_keys: en[sec] ? Object.keys(en[sec]) : []
            };
        }
        return acc;
    }, {})
}, null, 2));
