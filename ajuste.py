p = "www/index.html"
s = open(p, encoding="utf-8").read()
if "const NATIVO" in s:
    print("ja ajustado")
else:
    H = r'''/* ---- APK (Capacitor): salvar, enviar e imprimir de verdade ---- */
const NATIVO = !!(window.Capacitor && window.Capacitor.isNativePlatform && window.Capacitor.isNativePlatform());
function plug(n){ const C = window.Capacitor; return (C.Plugins && C.Plugins[n]) || (C.registerPlugin ? C.registerPlugin(n) : null); }
function bytesB64(bytes){
  let bin = '';
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
  return btoa(bin);
}
async function enviarB64(nome, b64, texto){
  try {
    const r = await plug('Filesystem').writeFile({path: nome, data: b64, directory: 'CACHE'});
    await plug('Share').share({title: nome, text: texto || '', url: r.uri, dialogTitle: 'Enviar arquivo'});
    return true;
  } catch (e) {
    const m = String((e && (e.message || e)) || '').toLowerCase();
    if (m.includes('cancel')) return true;
    notify('Não consegui abrir o compartilhar: ' + ((e && e.message) || e));
    return false;
  }
}
async function salvarB64(nome, b64){
  const FS = plug('Filesystem');
  try { await FS.requestPermissions(); } catch (e) {}
  const tent = [['EXTERNAL_STORAGE', 'Download/NotasEletrofase/', 'Download/NotasEletrofase'], ['DOCUMENTS', 'NotasEletrofase/', 'Documentos/NotasEletrofase']];
  let erro = '';
  for (const [dir, pre, rotulo] of tent) {
    try {
      await FS.writeFile({path: pre + nome, data: b64, directory: dir, recursive: true});
      notify('PDF salvo em ' + rotulo);
      return true;
    } catch (e) { erro = (e && e.message) || String(e); }
  }
  notify('Não deu para salvar (' + erro + '). Escolha onde guardar na próxima tela.');
  await new Promise(r => setTimeout(r, 2500));
  await enviarB64(nome, b64);
  return false;
}
'''
    def rep(a, b):
        global s
        if s.count(a) != 1:
            print("AVISO: trecho nao encontrado:", a[:50])
            return
        s = s.replace(a, b)
    rep("function pdfName() {", H + "\nfunction pdfName() {")
    rep("function baixarDireto(bytes) {\n",
        "function baixarDireto(bytes) {\n  if (NATIVO) { salvarB64(pdfName(), bytesB64(bytes)); return; }\n")
    rep("async function sendPDF() {\n  if (!currentNote) return;\n",
        "async function sendPDF() {\n  if (!currentNote) return;\n  if (NATIVO) { enviarB64(pdfName(), bytesB64(buildPDF(currentNote)), 'Recibo'); return; }\n")
    rep("  const url = 'https://wa.me/' + fone + '?text=' + encodeURIComponent(texto);\n",
        "  const url = 'https://wa.me/' + fone + '?text=' + encodeURIComponent(texto);\n  if (NATIVO) { window.location.href = url; return; }\n")
    rep("$('printBtn').addEventListener('click', () => { try {",
        "$('printBtn').addEventListener('click', () => { if (NATIVO) { if (currentNote) { notify('Na lista que abrir, escolha Imprimir'); enviarB64(pdfName(), bytesB64(buildPDF(currentNote)), 'Recibo'); } return; } try {")
    open(p, "w", encoding="utf-8").write(s)
    print("ajustado")
