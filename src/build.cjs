const fs=require('node:fs'); const path=require('node:path');const root=path.resolve(__dirname,'..');
const get=p=>fs.readFileSync(path.join(root,p),'utf8');
const js=get('src/passport.js');
const sample=JSON.stringify(get('examples/website-project.json')).replace(/</g,'\\u003c');
const video=JSON.stringify(get('examples/youtube-project.json')).replace(/</g,'\\u003c');
const extraction=JSON.stringify(get('src/extraction-prompt.txt')).replace(/</g,'\\u003c');
const template=get('src/index.template.html');
const html=template.replace('/* CORE */',()=>js).replace('/* SAMPLE */ null',()=>sample).replace('/* VIDEO */ null',()=>video).replace('/* EXTRACT */ null',()=>extraction);
fs.mkdirSync(path.join(root,'docs'),{recursive:true});fs.writeFileSync(path.join(root,'docs/index.html'),html);
