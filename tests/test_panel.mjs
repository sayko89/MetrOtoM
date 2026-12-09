// Sitedeki panel modelinin, canli/gunes.py içindeki Python modeliyle aynı sonucu verdiğini test eder.
// Python modeli pvlib referansına göre doğrulandı (results/15_gunes_dogrulama.json). Çalıştırma: node tests/test_panel.mjs
import { readFileSync } from "node:fs";
const html = readFileSync(new URL("../docs/index.html", import.meta.url), "utf8");
const src = html.slice(html.indexOf("const KEGIM="), html.indexOf("function statik(){"));
const panel = new Function(src + "; return panel;")();
const ref = JSON.parse(readFileSync(new URL("./panel_ornek.json", import.meta.url), "utf8"));
const v = panel(ref.rad, ref.t, ref.ay, 1).reduce((a, b) => a + b, 0);
if (Math.abs(v - ref.python_kwh) > 1e-6) { console.error("HATA", v, ref.python_kwh); process.exit(1); }
console.log(`Site panel modeli: ${v.toFixed(3)} kWh/kWp, Python ile aynı; pvlib referansı ${ref.pvlib_kwh.toFixed(3)} kWh/kWp ✓`);
