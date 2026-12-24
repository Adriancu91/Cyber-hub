// The page's decoder beside the Rust one, on the same row of frames (`cargo run --release --bin vectori -- FILE`).
//   node proba-decodor.mjs FILE
import { readFileSync } from "node:fs";
import vm from "node:vm";

const radacina = new URL("../../", import.meta.url);
const pagina = readFileSync(new URL("telecomanda/pagina/telecomanda.html", radacina), "utf8");
const script = pagina.match(/<script>([\s\S]*?)<\/script>/)[1];
const cripto = readFileSync(new URL("laborator-tuf/releu/pagina/cripto.js", radacina), "utf8");
const { Ecran } = vm.runInNewContext(script + "\n({ Ecran })", { TextEncoder, TextDecoder, console });

let rele = 0;
const spune = (ce, bun) => { console.log(`proba-decodor: ${ce} ${bun ? "da" : "GRESIT"}`); if (!bun) rele++; };
spune("criptarea din pagina = cripto.js al Laboratorului, octet cu octet", script.includes(cripto));

const b = readFileSync(process.argv[2]);
const copie = new Ecran.Copie();
let at = 0, bune = 0, refuzate = 0, diferite = 0;
while (at < b.length) {
  const bun = b[at] === 1, suma = b.readBigUInt64LE(at + 1), n = b.readUInt32LE(at + 9);
  const cadru = new Uint8Array(b.subarray(at + 13, at + 13 + n));
  at += 13 + n;
  let luat = true;
  try { copie.apply(cadru); } catch (e) {
    // A refusal is a message of ours, never an error of the language.
    if (e.constructor.name !== "Error") throw e;
    luat = false;
  }
  if (luat !== bun || (luat && BigInt("0x" + copie.hash()) !== suma)) diferite++;
  luat ? bune++ : refuzate++;
}
spune(`${bune} cadre bune si ${refuzate} refuzate: la fel ca in Rust (${diferite} diferite)`, diferite === 0 && bune > 1000 && refuzate > 300);
process.exit(rele ? 1 : 0);
