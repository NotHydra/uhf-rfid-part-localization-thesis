import { execSync } from 'node:child_process';
import { mkdirSync, chmodSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';
import { chromium } from '<external-workspace>/repository/traceability-application-server/node_modules/playwright/index.mjs';

const outDir = process.argv[2] || '<home>/Downloads/uhf-rfid-part-localization-thesis/thesis/black-box-testing/screenshots';
const resultsJsonPath = process.argv[3] || '<home>/Downloads/uhf-rfid-part-localization-thesis/thesis/black-box-testing/results/ui_checks.json';
const targetEpc = process.argv[4] || 'E280689400004035BB000001';
const baseUrl = 'http://127.0.0.1:8000';
const cropsDir = `${outDir}/crops`;

mkdirSync(outDir, { recursive: true });
mkdirSync(cropsDir, { recursive: true });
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

async function captureElementCrop(page, locator, cropPath, pad = 18) {
    const box = await locator.boundingBox();
    if (!box) {
        throw new Error(`Unable to compute boundingBox for crop: ${cropPath}`);
    }
    const clip = {
        x: Math.max(0, Math.floor(box.x - pad)),
        y: Math.max(0, Math.floor(box.y - pad)),
        width: Math.ceil(box.width + pad * 2),
        height: Math.ceil(box.height + pad * 2),
    };
    await page.screenshot({ path: cropPath, clip });
    chmodSync(cropPath, 0o644);
}

async function runFormValidationCase(page, opts) {
    await page.setViewportSize({ width: 1440, height: 1180 });
    await page.goto(`${baseUrl}/pre-machining/configuration/create`, { waitUntil: 'networkidle' });
    await page.waitForSelector('input#active_model_version', { timeout: 10000 });

    await opts.mutate(page);
    await page.click('button[type="submit"]');
    await page.waitForSelector('p.text-destructive', { timeout: 10000 });
    await page.waitForTimeout(350);

    const errTexts = (await page.locator('p.text-destructive').allInnerTexts())
        .map((t) => t.trim())
        .filter(Boolean);
    const primaryError = errTexts[0] ?? '';
    const stayedOnCreate = page.url().includes('/pre-machining/configuration/create');

    const fullPath = `${outDir}/${opts.fullFilename}`;
    await page.screenshot({ path: fullPath, fullPage: true });
    chmodSync(fullPath, 0o644);

    let cropPath = null;
    if (opts.cropFilename && opts.cropLocator) {
        cropPath = `${cropsDir}/${opts.cropFilename}`;
        await captureElementCrop(page, opts.cropLocator(page), cropPath, 16);
    }

    return {
        url: '/pre-machining/configuration/create',
        error_visible: primaryError.length > 0,
        error_text: primaryError,
        all_error_texts: errTexts,
        stayed_on_create_form: stayedOnCreate,
        screenshot: fullPath,
        crop_screenshot: cropPath,
    };
}

try {
    const context = await browser.newContext({
        viewport: { width: 1600, height: 1200 },
        deviceScaleFactor: 2,
    });
    const page = await context.newPage();

    // Authenticate via local admin bypass credentials
    await page.goto(`${baseUrl}/login`, { waitUntil: 'networkidle' });
    await page.waitForSelector('input#username', { timeout: 15000 });
    await page.fill('input#username', username);
    await page.fill('input#password', password);
    await Promise.all([
        page.waitForURL((url) => !url.pathname.endsWith('/login'), { timeout: 15000 }),
        page.click('button[type="submit"]'),
    ]);
    await page.waitForLoadState('networkidle');

    // BB-16: Happy-path Configuration page (/pre-machining/configuration)
    await page.goto(`${baseUrl}/pre-machining/configuration`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(600);
    const configBody = await page.locator('main').innerText();
    const cfgPath = `${outDir}/bb16_konfigurasi_model_v2.png`;
    await page.setViewportSize({ width: 1600, height: 1220 });
    await page.waitForTimeout(300);
    await page.screenshot({ path: cfgPath, fullPage: true });
    chmodSync(cfgPath, 0o644);

    uiSummary.bb16 = {
        url: '/pre-machining/configuration',
        has_online_badge: configBody.includes('ONLINE'),
        has_calibration_version: configBody.includes('CALIB-PREMACHINING-V2-BEST-RAW-20261207'),
        has_ldpl_lls: configBody.includes('LDPL_LLS'),
        has_interval_2500: configBody.includes('2500') || configBody.includes('2.5'),
        screenshot: cfgPath,
    };

    // BB-17: Unregistered / unavailable calibration JSON version
    uiSummary.bb17 = await runFormValidationCase(page, {
        fullFilename: 'bb17_validasi_kalibrasi_asing.png',
        cropFilename: 'bb17_crop.png',
        cropLocator: (p) => p.locator('[data-guided-tour="location-config-form-fields"] > div.grid').nth(1),
        mutate: async (p) => {
            await p.fill('input#active_model_version', 'UNKNOWN-VERSION-X');
        },
    });

    // BB-18: Collinear 3 antennas -> InvalidAntennaGeometryException::forCollinear
    uiSummary.bb18 = await runFormValidationCase(page, {
        fullFilename: 'bb18_validasi_kolinear.png',
        cropFilename: 'bb18_crop.png',
        cropLocator: (p) => p.locator('[data-guided-tour="location-config-form-fields"] > div.border-t'),
        mutate: async (p) => {
            const antRows = p.locator('[data-guided-tour="location-config-form-fields"] .grid.grid-cols-2');
            for (let i = 0; i < 3; i++) {
                const inputs = antRows.nth(i).locator('input');
                const val = String(i + 1);
                await inputs.nth(1).fill(val); // x_m
                await inputs.nth(2).fill(val); // y_m
            }
        },
    });

    // BB-19: Out-of-bounds antenna coordinate (x_m = 15.0 > 13.0 m)
    uiSummary.bb19 = await runFormValidationCase(page, {
        fullFilename: 'bb19_validasi_antena_oob.png',
        cropFilename: 'bb19_crop.png',
        cropLocator: (p) => p.locator('[data-guided-tour="location-config-form-fields"] > div.border-t'),
        mutate: async (p) => {
            const firstAntInputs = p.locator('[data-guided-tour="location-config-form-fields"] .grid.grid-cols-2').first().locator('input');
            await firstAntInputs.nth(1).fill('15');
        },
    });

    // BB-20: Duplicate antenna (X, Y) positions (Port 2 copied from Port 1: 0.70, 3.30)
    uiSummary.bb20 = await runFormValidationCase(page, {
        fullFilename: 'bb20_validasi_posisi_duplikat.png',
        mutate: async (p) => {
            const antRows = p.locator('[data-guided-tour="location-config-form-fields"] .grid.grid-cols-2');
            const ant1Inputs = antRows.nth(0).locator('input');
            const ant2Inputs = antRows.nth(1).locator('input');
            const x1 = await ant1Inputs.nth(1).inputValue();
            const y1 = await ant1Inputs.nth(2).inputValue();
            await ant2Inputs.nth(1).fill(x1);
            await ant2Inputs.nth(2).fill(y1);
        },
    });

    // BB-21: Duplicate antenna port number (Port 2 set to 1 -> [1, 1, 3])
    uiSummary.bb21 = await runFormValidationCase(page, {
        fullFilename: 'bb21_validasi_port_duplikat.png',
        mutate: async (p) => {
            const ant2Inputs = p.locator('[data-guided-tour="location-config-form-fields"] .grid.grid-cols-2').nth(1).locator('input');
            await ant2Inputs.nth(0).fill('1');
        },
    });

    // BB-22: Update interval out of bounds (300 ms < 500 ms minimum)
    uiSummary.bb22 = await runFormValidationCase(page, {
        fullFilename: 'bb22_validasi_interval_batas.png',
        cropFilename: 'bb22_crop.png',
        cropLocator: (p) => p.locator('[data-guided-tour="location-config-form-fields"] > div.grid').nth(0),
        mutate: async (p) => {
            await p.fill('input#update_interval_ms', '300');
        },
    });

    // BB-23: Bounding box dimension out of bounds (bounding_box_x_meters = 0.5 < 1.0 m)
    uiSummary.bb23 = await runFormValidationCase(page, {
        fullFilename: 'bb23_validasi_bounding_box.png',
        mutate: async (p) => {
            await p.fill('input#bounding_box_x_meters', '0.5');
        },
    });

    // BB-15A: Monitoring 2D map & search/filter verification
    await page.setViewportSize({ width: 1600, height: 1200 });
    await page.goto(`${baseUrl}/pre-machining/monitoring`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(700);
    await page.locator('button:has-text("Tampilan")').click();
    await page.locator('[role="menuitemcheckbox"]:has-text("Radar Minimap")').click();
    await page.keyboard.press('Escape');
    await page.waitForTimeout(300);

    const searchInput = page.locator('[data-guided-tour="pre-machining-map-filters"] input').first();
    await searchInput.fill(targetEpc);
    await searchInput.blur();
    await page.keyboard.press('Escape');
    await page.waitForTimeout(500);
    const sidebarText = await page.locator('[data-guided-tour="pre-machining-map-sidebar"]').innerText();
    const mapText = await page.locator('main').innerText();

    const mapPath = `${outDir}/bb15a_monitoring_peta_terkini_filter.png`;
    await page.setViewportSize({ width: 1600, height: 1280 });
    await page.waitForTimeout(300);
    await page.screenshot({ path: mapPath, fullPage: true });
    chmodSync(mapPath, 0o644);

    // BB-15B: Open Drawer for targetEpc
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
    const drawerPath = `${outDir}/bb15b_monitoring_drawer_riwayat.png`;
    await page.screenshot({ path: drawerPath, fullPage: false });
    chmodSync(drawerPath, 0o644);

    uiSummary.bb15 = {
        url: '/pre-machining/monitoring',
        filtered_epc_visible: sidebarText.includes(targetEpc) || sidebarText.includes('BB000001'),
        has_status_badge: mapText.includes('Terbaca Aktif') || mapText.includes('Posisi Ditahan'),
        drawer_opened: drawerText.includes('Versi Kalibrasi Aktif'),
        drawer_has_calibration: drawerText.includes('CALIB-PREMACHINING-V2-BEST-RAW-20261207'),
        drawer_has_history: drawerText.includes('RIWAYAT KOORDINAT TERBARU') || drawerText.includes('Riwayat Koordinat Terbaru'),
        screenshots: [mapPath, drawerPath],
    };

    writeFileSync(resultsJsonPath, JSON.stringify(uiSummary, null, 2));
    console.log(JSON.stringify(uiSummary, null, 2));
} finally {
    await browser.close();
}
