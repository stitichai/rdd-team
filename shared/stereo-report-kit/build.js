// 立体视角 HTML 参数化构建器
// 用法：node build.js <config.js> <输出.html>
// 模板真源：../stereo-lens-reference.html（相对本脚本解析，随团队目录整体迁移可用）
const fs = require('fs');
const path = require('path');

const [,, cfgPath, outPath] = process.argv;
if (!cfgPath || !outPath) {
  console.error('Usage: node build.js <config.js> <output.html>');
  process.exit(1);
}
const cfg = require(path.resolve(cfgPath));
const defaultTpl = path.resolve(__dirname, '..', 'stereo-lens-reference.html');
const fallbackTpl = path.resolve(__dirname, 'reference-base.html');
let tplPath = fs.existsSync(defaultTpl) ? defaultTpl : fallbackTpl;
const tIdx = process.argv.indexOf('--template');
if (tIdx >= 0 && process.argv[tIdx + 1]) tplPath = path.resolve(process.argv[tIdx + 1]);
let html = fs.readFileSync(tplPath, 'utf8').replace(/\r\n/g, '\n');

const runtime = fs.readFileSync(path.join(__dirname, 'override-runtime.js'), 'utf8');
const inject = '\nvar __REPORT_DATA__ = ' + JSON.stringify(cfg) + ';\n' + runtime + '\n';

const anchor = '(function buildDock(){';
if (html.indexOf(anchor) < 0) throw new Error('anchor buildDock not found in template: ' + tplPath);
html = html.replace(anchor, inject + anchor);

// 静态 DOM 同步（直读快照与运行时一致；顶栏三主模块按钮已在参考件原生内置）
html = html.replace(/<title>[^<]*<\/title>/, '<title>' + cfg.pageTitle.replace(/&/g, '&amp;') + '</title>');
html = html.replace(/<div class="brand">[\s\S]*?<\/div>\s*<div class="hud-r">/,
  '<div class="brand"><span class="brand-dot"></span>' + cfg.brandText + '<span class="brand-sep">/</span><span class="brand-sub">反向尽调 · 立体视角</span></div>\n  <div class="hud-r">');
html = html.replace(/<button class="core" id="core"[\s\S]*?<\/button>/,
  '<button class="core" id="core" type="button" aria-label="综合评分 ' + cfg.homeScore + ' · ' + cfg.homeVerdict + '，点击查看综合评分板">\n'
  + '  <span class="core-cap">综合评分</span>\n'
  + '  <span class="core-score">' + cfg.homeScore + '</span>\n'
  + '  <span class="core-verdict">' + cfg.homeVerdict + '</span>\n'
  + '  <span class="core-cta">点击看评分板<i>›</i></span>\n'
  + '</button>');
html = html.replace(/(<div class="core-note" id="coreNote">)[\s\S]*?(<\/div>)/, '$1' + cfg.homeNote + '$2');

fs.mkdirSync(path.dirname(outPath), { recursive: true });
fs.writeFileSync(outPath, html, 'utf8');
console.log('wrote', outPath, Buffer.byteLength(html), 'bytes');
