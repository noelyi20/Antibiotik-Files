const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');

const ARTIFACTS_DIR = 'C:\\Users\\ASUS\\.gemini\\antigravity\\brain\\3ecaba22-9a38-4a19-9ccb-eca381daff40';
const USER_DATA_DIR = path.join(ARTIFACTS_DIR, 'scratch', 'edge_profile_wide');

async function run() {
    if (!fs.existsSync(USER_DATA_DIR)) {
        fs.mkdirSync(USER_DATA_DIR, { recursive: true });
    }

    const edgeProc = spawn('C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', [
        '--remote-debugging-port=9222',
        '--headless=new',
        '--disable-gpu',
        '--no-first-run',
        '--no-default-browser-check',
        `--user-data-dir=${USER_DATA_DIR}`,
        'about:blank'
    ]);

    await new Promise(r => setTimeout(r, 2000));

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

    async function capture(filename, width, height) {
        await send('Emulation.setDeviceMetricsOverride', {
            width,
            height,
            deviceScaleFactor: 1,
            mobile: width < 768
        });
        await new Promise(r => setTimeout(r, 500));
        const res = await send('Page.captureScreenshot', { format: 'png' });
        fs.writeFileSync(path.join(ARTIFACTS_DIR, filename), Buffer.from(res.result.data, 'base64'));
        console.log(`[Captured] ${filename} (${width}x${height})`);
    }

    console.log('[Test] Navigating to #/profil (Login view)...');
    await send('Page.navigate', { url: 'http://127.0.0.1:8000/#/profil' });
    await new Promise(r => setTimeout(r, 2000));

    // Clear session so we see the unauthenticated portal
    await send('Runtime.evaluate', {
        expression: `
            localStorage.clear();
            var el = document.querySelector('[x-data]');
            if (el && Alpine) {
                var d = Alpine.$data(el);
                d.userLoggedIn = false;
                d.adminLoggedIn = false;
                d.userToken = null;
                d.adminToken = null;
                d.currentRoute = 'profil';
                d.userAuthTab = 'login';
            }
        `
    });
    await new Promise(r => setTimeout(r, 1000));

    // Capture wide desktop (1440x900)
    await capture('portal-wide-desktop-1440.png', 1440, 900);
    // Capture standard desktop (1280x800)
    await capture('portal-wide-desktop-1280.png', 1280, 800);

    // Switch to register tab
    await send('Runtime.evaluate', {
        expression: `
            var el = document.querySelector('[x-data]');
            if (el && Alpine) {
                Alpine.$data(el).setUserAuthTab('register');
            }
        `
    });
    await new Promise(r => setTimeout(r, 1000));
    await capture('portal-wide-register-1440.png', 1440, 1050);

    // Capture mobile
    await capture('portal-wide-mobile-390.png', 390, 844);

    ws.close();
    edgeProc.kill();
    console.log('[Done] All screenshots captured successfully.');
    process.exit(0);
}

run().catch(e => {
    console.error(e);
    process.exit(1);
});
