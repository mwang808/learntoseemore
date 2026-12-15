import {readFileSync, existsSync} from 'node:fs';
const works = JSON.parse(readFileSync(new URL('../src/data/artworks.json', import.meta.url)));
const errors = [];
for (const a of works) {
 if (a.status !== 'published') errors.push(`${a.id}: editorial approval missing`);
 if (a.imageCredit?.status !== 'verified' || !a.image || !existsSync(new URL('../public'+a.image, import.meta.url))) errors.push(`${a.id}: image not cleared`);
 for (const lang of ['en','zh']) for (const f of a.content?.[lang]?.facts ?? []) if (f.verification !== 'verified') errors.push(`${a.id}/${lang}: ${f.label} not verified`);
}
if (errors.length) { console.error(errors.join('\n')); process.exitCode=1; } else console.log('Release data gate passed');
