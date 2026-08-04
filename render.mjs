import { chromium } from 'playwright';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __dirname = dirname(fileURLToPath(import.meta.url));

async function render() {
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 2 });

  // Editorial - Page 1 & 3
  await page.goto(`file://${join(__dirname, 'index-editorial.html')}`);
  await page.waitForTimeout(500);
  
  const page01 = await page.locator('#page-01');
  await page01.screenshot({ path: 'output/01-chanel-cf.png' });
  console.log('✓ 01-chanel-cf.png');

  const page03 = await page.locator('#page-03');
  await page03.screenshot({ path: 'output/03-lv-neverfull.png' });
  console.log('✓ 03-lv-neverfull.png');

  // Swiss - Page 2
  await page.goto(`file://${join(__dirname, 'index-swiss.html')}`);
  await page.waitForTimeout(500);
  
  const page02 = await page.locator('#page-02');
  await page02.screenshot({ path: 'output/02-hermes-birkin.png' });
  console.log('✓ 02-hermes-birkin.png');

  await browser.close();
  console.log('\n✅ 3张封面图已生成');
}

render().catch(console.error);
