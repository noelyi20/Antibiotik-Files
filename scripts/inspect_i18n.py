import subprocess, json

node_script = """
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
"""

with open('scripts/run_node.js', 'w', encoding='utf-8') as f:
    f.write(node_script)

res = subprocess.run(['node', 'scripts/run_node.js'], capture_output=True, text=True, check=True)
data = json.loads(res.stdout)

print("ID Sections:", data["id_sections"])
total_id_keys = 0
total_missing = 0
for sec, details in data["details"].items():
    id_k = set(details["id_keys"])
    en_k = set(details["en_keys"])
    diff = id_k - en_k
    total_id_keys += len(id_k)
    total_missing += len(diff)
    print(f"Section [{sec}]: {len(id_k)} keys. Missing in EN: {len(diff)}")
    if diff:
        print(f"  Missing keys in EN: {diff}")
print(f"Total keys across sections: {total_id_keys}. Total missing in EN: {total_missing}")
