#!/usr/bin/env node
// Build a deterministic ISO-date → Umm al-Qura Hijri label map for a product's demo content.
// Usage: node build_hijri_map.mjs products/<id>/content/demo [extra ISO dates...]
// Writes <dir>/hijri.json. Renderers look dates up instead of storing *_hijri fields,
// so shared record contracts stay unchanged. Re-run whenever demo dates change.
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const dir = process.argv[2];
if (!dir) {
  console.error('usage: node build_hijri_map.mjs <demo-content-dir>');
  process.exit(2);
}

const ISO = /^\d{4}-\d{2}-\d{2}$/;
const dates = new Set(process.argv.slice(3).filter((value) => /^\d{4}-\d{2}-\d{2}$/.test(value)));
const walk = (value) => {
  if (typeof value === 'string' && ISO.test(value)) dates.add(value);
  else if (Array.isArray(value)) value.forEach(walk);
  else if (value && typeof value === 'object') Object.values(value).forEach(walk);
};

for (const name of readdirSync(dir).sort()) {
  if (!name.endsWith('.json') || name === 'hijri.json') continue;
  walk(JSON.parse(readFileSync(join(dir, name), 'utf8')));
}

const format = new Intl.DateTimeFormat('ar-SA-u-ca-islamic-umalqura-nu-latn', {
  day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC',
});
const map = Object.fromEntries(
  [...dates].sort().map((iso) => [iso, format.format(new Date(`${iso}T12:00:00Z`))]),
);
writeFileSync(join(dir, 'hijri.json'), JSON.stringify({ schema_version: 1, calendar: 'islamic-umalqura', dates: map }, null, 2) + '\n');
console.log(`hijri.json: ${Object.keys(map).length} dates`);
