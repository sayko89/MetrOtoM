// Sitedeki JavaScript ET₀ hesabının FAO-56 Örnek 18 ile doğrulaması. Çalıştırma: node tests/test_et0.mjs
import { readFileSync } from "node:fs";
const html = readFileSync(new URL("../docs/index.html", import.meta.url), "utf8");
const src = html.slice(html.indexOf("function et0Gun("), html.indexOf("function et0(t,"));
const et0Gun = new Function(src + "; return et0Gun;")();
const v = et0Gun(21.5, 12.3, 1.409, 2.078, 22.07, 50.80, 187, 100);
if (Math.abs(v - 3.88) > 0.05) { console.error("HATA", v); process.exit(1); }
console.log(`Site ET0: ${v.toFixed(2)} mm/gün (FAO-56: 3,88 ≈ 3,9) ✓`);
