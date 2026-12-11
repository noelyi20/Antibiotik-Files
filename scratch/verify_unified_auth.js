const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');

const ARTIFACTS_DIR = 'C:\\Users\\ASUS\\.gemini\\antigravity\\brain\\3ecaba22-9a38-4a19-9ccb-eca381daff40';
const USER_DATA_DIR = path.join(ARTIFACTS_DIR, 'scratch', 'edge_profile_unified');

async function runTest() {
    console.log('[Test] Starting headless Edge with CDP...');
    const edgePath = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
    
    // Clean user data dir if exists
    if (!fs.existsSync(USER_DATA_DIR)) {
        fs.mkdirSync(USER_DATA_DIR, { recursive: true });
    }

    const edgeProc = spawn(edgePath, [
        '--remote-debugging-port=9222',
        '--headless=new',
        '--disable-gpu',
        '--no-first-run',
        '--no-default-browser-check',
        `--user-data-dir=${USER_DATA_DIR}`,
        'about:blank'
    ]);

    await new Promise(r => setTimeout(r, 2000));

    // Connect to CDP page target
    const wsUrl = await new Promise((resolve, reject) => {
        http.get('http://127.0.0.1:9222/json/list', res => {
            let data = '';
            res.on('data', chunk => data += chunk);
            res.on('end', () => {
                const targets = JSON.parse(data);
                const pageTarget = targets.find(t => t.type === 'page') || targets[0];
                resolve(pageTarget.webSocketDebuggerUrl);
            });
        }).on('error', reject);
    });

    const ws = new WebSocket(wsUrl);

    let id = 1;
    const pending = new Map();

    ws.onmessage = (event) => {
        const msg = JSON.parse(event.data);
        if (msg.id && pending.has(msg.id)) {
            pending.get(msg.id)(msg);
            pending.delete(msg.id);
        }
    };

    await new Promise(r => {
        if (ws.readyState === WebSocket.OPEN) r();
        else ws.onopen = r;
    });

    function send(method, params = {}) {
        return new Promise(resolve => {
            const reqId = id++;
            pending.set(reqId, resolve);
            ws.send(JSON.stringify({ id: reqId, method, params }));
        });
    }

    await send('Page.enable');
    await send('Runtime.enable');
    await send('Emulation.setDeviceMetricsOverride', {
        width: 1280,
        height: 800,
        deviceScaleFactor: 1,
        mobile: false
    });

    async function screenshot(filename) {
        const res = await send('Page.captureScreenshot', { format: 'png' });
        const buf = Buffer.from(res.result.data, 'base64');
        const outPath = path.join(ARTIFACTS_DIR, filename);
        fs.writeFileSync(outPath, buf);
        console.log(`[Screenshot Saved] -> ${filename}`);
    }

    async function evaluate(expression) {
        const res = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
        return res.result ? res.result.value : null;
    }

    console.log('[Test 1] Navigating to http://127.0.0.1:8000/#/admin as unauthenticated guest...');
    await send('Page.navigate', { url: 'http://127.0.0.1:8000/#/admin' });
    await new Promise(r => setTimeout(r, 2000));

    // Clear any leftover storage
    await evaluate(`
        localStorage.clear();
        window.location.reload();
    `);
    await new Promise(r => setTimeout(r, 2000));

    await screenshot('unified-admin-unauth-gate.png');

    console.log('[Test 2] Navigating to http://127.0.0.1:8000/#/profil (Unified Login)...');
    await send('Page.navigate', { url: 'http://127.0.0.1:8000/#/profil' });
    await new Promise(r => setTimeout(r, 2000));
    await screenshot('unified-login-portal-screen.png');

    console.log('[Test 3] Logging in as regular patient (budisantoso)...');
    const patientLoginRes = await evaluate(`
        (async function() {
            var el = document.querySelector('[x-data]');
            var data = Alpine.$data(el);
            data.userLoginForm.username = 'budisantoso';
            data.userLoginForm.password = 'newpassword123';
            await data.submitUserLogin();
            return {
                userLoggedIn: data.userLoggedIn,
                adminLoggedIn: data.adminLoggedIn,
                currentRoute: data.currentRoute,
                role: data.userProfile ? data.userProfile.role : null
            };
        })()
    `);
    console.log('[Patient Login Result]:', patientLoginRes);
    await new Promise(r => setTimeout(r, 1000));
    await screenshot('unified-patient-dashboard.png');

    console.log('[Test 4] Patient tries to access #/admin...');
    await evaluate(`
        (function() {
            var el = document.querySelector('[x-data]');
            var data = Alpine.$data(el);
            data.navigate('admin');
        })()
    `);
    await new Promise(r => setTimeout(r, 1500));
    await screenshot('unified-patient-restricted-admin.png');

    console.log('[Test 5] Logging out patient and logging in as Administrator (admin)...');
    const adminLoginRes = await evaluate(`
        (async function() {
            var el = document.querySelector('[x-data]');
            var data = Alpine.$data(el);
            await data.logoutUser();
            data.userLoginForm.username = 'admin';
            data.userLoginForm.password = 'adminmedilens2026';
            await data.submitUserLogin();
            return {
                userLoggedIn: data.userLoggedIn,
                adminLoggedIn: data.adminLoggedIn,
                currentRoute: data.currentRoute,
                role: data.userProfile ? data.userProfile.role : null,
                medsCount: data.medicinesList ? data.medicinesList.length : 0
            };
        })()
    `);
    console.log('[Admin Login Result]:', adminLoginRes);
    await new Promise(r => setTimeout(r, 2000));
    await screenshot('unified-admin-crud-dashboard.png');

    console.log('[Test 6] Admin visits #/profil to verify unified admin profile...');
    await evaluate(`
        (function() {
            var el = document.querySelector('[x-data]');
            var data = Alpine.$data(el);
            data.navigate('profil');
        })()
    `);
    await new Promise(r => setTimeout(r, 1500));
    await screenshot('unified-admin-on-profil.png');

    console.log('[Test 7] Unified logout from profile...');
    const logoutRes = await evaluate(`
        (async function() {
            var el = document.querySelector('[x-data]');
            var data = Alpine.$data(el);
            await data.logoutUser();
            return {
                userLoggedIn: data.userLoggedIn,
                adminLoggedIn: data.adminLoggedIn,
                userToken: data.userToken,
                adminToken: data.adminToken
            };
        })()
    `);
    console.log('[Logout Result]:', logoutRes);
    await new Promise(r => setTimeout(r, 1000));
    await screenshot('unified-logged-out-state.png');

    console.log('[SUCCESS] All tests completed successfully!');
    ws.close();
    edgeProc.kill();
    process.exit(0);
}

runTest().catch(err => {
    console.error('Test error:', err);
    process.exit(1);
});
