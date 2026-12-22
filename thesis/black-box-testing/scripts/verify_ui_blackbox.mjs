import { execSync } from 'node:child_process';
import { mkdirSync, chmodSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';
import { chromium } from '<external-workspace>/repository/traceability-application-server/node_modules/playwright/index.mjs';

const outDir = process.argv[2] || '<repo-root>/thesis/black-box-testing/screenshots';
const resultsJsonPath = process.argv[3] || '<repo-root>/thesis/black-box-testing/results/ui_checks.json';
const targetEpc = process.argv[4] || 'E280689400004035BB000001';
const baseUrl = 'http://127.0.0.1:8000';

mkdirSync(outDir, { recursive: true });
mkdirSync(dirname(resultsJsonPath), { recursive: true });

const credsJson = execSync(
    'docker exec -e HOME=/tmp traceability-workspace-app-1 php artisan tinker --execute="echo json_encode([\'u\' => config(\'auth.local_admin_bypass.username\'), \'p\' => config(\'auth.local_admin_bypass.password\')]);"',
    { encoding: 'utf-8' },
);
const { u: username, p: password } = JSON.parse(credsJson.trim().split('\n').pop());

const browser = await chromium.launch({
    executablePath: '/usr/bin/google-chrome',
    headless: true,
    args: ['--no-sandbox', '--disable-gpu'],
});

const uiSummary = {};

try {
    const context = await browser.newContext({
        viewport: { width: 1600, height: 1200 },
        deviceScaleFactor: 2,
    });
    const page = await context.newPage();

    await page.goto(`${baseUrl}/login`, { waitUntil: 'networkidle' });
    await page.waitForSelector('input#username', { timeout: 15000 });
    await page.fill('input#username', username);
    await page.fill('input#password', password);
    await Promise.all([
        page.waitForURL((url) => !url.pathname.endsWith('/login'), { timeout: 15000 }),
        page.click('button[type="submit"]'),
    ]);
    await page.waitForLoadState('networkidle');

    // BB-11: Configuration page (/pre-machining/configuration)
    await page.goto(`${baseUrl}/pre-machining/configuration`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(600);
    const configBody = await page.locator('main').innerText();
    uiSummary.bb11 = {
        url: '/pre-machining/configuration',
        has_online_badge: configBody.includes('ONLINE'),
        has_calibration_version: configBody.includes('CALIB-PREMACHINING-V2-BEST-RAW-20261207'),
        has_ldpl_lls: configBody.includes('LDPL_LLS'),
        has_interval_2500: configBody.includes('2500') || configBody.includes('2.5'),
    };
    const cfgPath = `${outDir}/bb11_konfigurasi_model_v2.png`;
    await page.setViewportSize({ width: 1600, height: 1220 });
    await page.waitForTimeout(300);
    await page.screenshot({ path: cfgPath, fullPage: true });
    chmodSync(cfgPath, 0o644);

    // BB-11 (DIR-004): Live UI validation error notifications on /pre-machining/configuration/create
    await page.goto(`${baseUrl}/pre-machining/configuration/create`, { waitUntil: 'networkidle' });
    await page.waitForSelector('input#active_model_version', { timeout: 10000 });

    // 11a: Unavailable / unregistered calibration JSON version
    await page.fill('input#active_model_version', 'UNKNOWN-VERSION-X');
    await page.click('button[type="submit"]');
    await page.waitForSelector('p.text-destructive', { timeout: 10000 });
    await page.waitForTimeout(400);
    const unknownCalErrorText = (await page.locator('p.text-destructive').first().innerText()).trim();
    const cfgErrPath = `${outDir}/bb11b_konfigurasi_validasi_error.png`;
    await page.setViewportSize({ width: 1600, height: 1180 });
    await page.waitForTimeout(250);
    await page.screenshot({ path: cfgErrPath, fullPage: true });
    chmodSync(cfgErrPath, 0o644);

    // 11b: Collinear antenna coordinates -> InvalidAntennaGeometryException notification
    await page.goto(`${baseUrl}/pre-machining/configuration/create`, { waitUntil: 'networkidle' });
    await page.waitForSelector('input#active_model_version', { timeout: 10000 });
    const antRows = page.locator('[data-guided-tour="location-config-form-fields"] .grid.grid-cols-2');
    for (let i = 0; i < 3; i++) {
        const inputs = antRows.nth(i).locator('input');
        const val = String(i + 1);
        await inputs.nth(1).fill(val); // x_m
        await inputs.nth(2).fill(val); // y_m
    }
    await page.click('button[type="submit"]');
    await page.waitForSelector('p.text-destructive', { timeout: 10000 });
    await page.waitForTimeout(350);
    const collinearErrorText = (await page.locator('p.text-destructive').first().innerText()).trim();

    // 11c: Out-of-bounds antenna coordinate (x_m = 15.0 > 13.0 m)
    await page.goto(`${baseUrl}/pre-machining/configuration/create`, { waitUntil: 'networkidle' });
    await page.waitForSelector('input#active_model_version', { timeout: 10000 });
    const firstAntInputs = page.locator('[data-guided-tour="location-config-form-fields"] .grid.grid-cols-2').first().locator('input');
    await firstAntInputs.nth(1).fill('15');
    await page.click('button[type="submit"]');
    await page.waitForSelector('p.text-destructive', { timeout: 10000 });
    await page.waitForTimeout(350);
    const oobAntennaErrorText = (await page.locator('p.text-destructive').first().innerText()).trim();

    // Confirm we remained blocked on /create (never redirected to publish)
    const stayedOnCreateUrl = page.url().includes('/pre-machining/configuration/create');

    uiSummary.bb11 = {
        ...uiSummary.bb11,
        unknown_cal_error_visible: unknownCalErrorText.length > 0,
        unknown_cal_error_text: unknownCalErrorText,
        collinear_error_visible: collinearErrorText.length > 0,
        collinear_error_text: collinearErrorText,
        oob_antenna_error_visible: oobAntennaErrorText.length > 0,
        oob_antenna_error_text: oobAntennaErrorText,
        stayed_on_create_form: stayedOnCreateUrl,
        validation_error_screenshot: cfgErrPath,
    };

    // BB-10A: Monitoring 2D map & search/filter verification
    await page.goto(`${baseUrl}/pre-machining/monitoring`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(700);
    await page.locator('button:has-text("Tampilan")').click();
    await page.locator('[role="menuitemcheckbox"]:has-text("Radar Minimap")').click();
    await page.keyboard.press('Escape');
    await page.waitForTimeout(300);

    const searchInput = page.locator('[data-guided-tour="pre-machining-map-filters"] input').first();
    await searchInput.fill(targetEpc);
    await searchInput.blur();
    await page.waitForTimeout(500);
    const sidebarText = await page.locator('[data-guided-tour="pre-machining-map-sidebar"]').innerText();
    const mapText = await page.locator('main').innerText();

    const mapPath = `${outDir}/bb10a_monitoring_peta_terkini_filter.png`;
    await page.setViewportSize({ width: 1600, height: 1280 });
    await page.waitForTimeout(300);
    await page.screenshot({ path: mapPath, fullPage: true });
    chmodSync(mapPath, 0o644);

    // BB-10B: Open Drawer for targetEpc
    await page.setViewportSize({ width: 1600, height: 1360 });
    await page.keyboard.press('Control+b');
    await page.waitForTimeout(350);
    const partCard = page.locator('[data-guided-tour="pre-machining-map-sidebar"] .cursor-pointer').first();
    await partCard.click();
    await page.waitForSelector('text=Versi Kalibrasi Aktif', { timeout: 10000 });
    await page.waitForSelector('text=Riwayat Koordinat Terbaru', { timeout: 10000 });
    await page.waitForTimeout(500);
    const drawerText = await page.locator('[role="dialog"]').innerText();
    await page.evaluate(() => {
        const dlg = document.querySelector('[role="dialog"]');
        const scrollEl = dlg?.querySelector('.overflow-y-auto');
        if (scrollEl) scrollEl.scrollTop = 280;
    });
    await page.waitForTimeout(400);
    const drawerPath = `${outDir}/bb10b_monitoring_drawer_riwayat.png`;
    await page.screenshot({ path: drawerPath, fullPage: false });
    chmodSync(drawerPath, 0o644);

    uiSummary.bb10 = {
        url: '/pre-machining/monitoring',
        filtered_epc_visible: sidebarText.includes(targetEpc) || sidebarText.includes('BB000001'),
        has_status_badge: mapText.includes('Terbaca Aktif') || mapText.includes('Posisi Ditahan'),
        drawer_opened: drawerText.includes('Versi Kalibrasi Aktif'),
        drawer_has_calibration: drawerText.includes('CALIB-PREMACHINING-V2-BEST-RAW-20261207'),
        drawer_has_history: drawerText.includes('RIWAYAT KOORDINAT TERBARU') || drawerText.includes('Riwayat Koordinat Terbaru'),
        screenshots: [cfgPath, mapPath, drawerPath],
    };

    writeFileSync(resultsJsonPath, JSON.stringify(uiSummary, null, 2));
    console.log(JSON.stringify(uiSummary, null, 2));
} finally {
    await browser.close();
}
