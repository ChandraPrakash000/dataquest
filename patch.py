from pathlib import Path
p=Path('/mnt/data/dqv6work/v5.js')
s=p.read_text()
# replace dashboard descriptive copy
s=s.replace('Optional sync via your own Supabase project. Local progress continues to work without an account.','Sign in once on each device. Your progress syncs automatically whenever you make a change.')
start=s.index('function v5syncUI(){')
end=s.index('(function(){let nav=', start)
new=r'''const DQ_SUPABASE_URL='https://qvbacxqhcwrypjlgolod.supabase.co';
const DQ_SUPABASE_KEY='sb_publishable_H3B2V_MjTXoR5hViSHNaOA_26UypK2l';
const DQ_SESSION='dq-supabase-session';
let dqSyncTimer=null,dqSyncBusy=false,dqSyncPending=false,dqLastSync=0;
function v5cfg(){return {url:DQ_SUPABASE_URL,key:DQ_SUPABASE_KEY}}
function v5sess(){try{return JSON.parse(localStorage.getItem(DQ_SESSION)||'{}')}catch(e){return {}}}
function v5msg(t){let e=document.getElementById('v5syncmsg');if(e)e.textContent=t;}
function v5syncUI(){let s=v5sess();return `<div class="card" style="margin-top:10px"><div class="eyebrow">CLOUD ACCOUNT</div>${s.access_token?`<p><b>Signed in as ${esc(s.user?.email||'your account')}</b></p><p class="sql-meta">Automatic sync is enabled. Your progress is private to your account.</p><div class="actions"><button class="btn secondary" onclick="v5cloud('sync')">Sync now</button><button class="btn ghost" onclick="v5auth('logout')">Sign out</button></div>`:`<p class="muted">Create an account or sign in to sync your learning across devices. Use the same account on each device.</p><label class="sql-meta">Email</label><input id="sbemail" class="search" style="width:100%;margin:4px 0 10px" type="email" autocomplete="email" placeholder="you@example.com"><label class="sql-meta">Password</label><input id="sbpass" class="search" style="width:100%;margin:4px 0 10px" type="password" autocomplete="current-password" placeholder="At least 8 characters"><div class="actions"><button class="btn" onclick="v5auth('signup')">Create account</button><button class="btn secondary" onclick="v5auth('login')">Sign in</button></div>`}<div id="v5syncmsg" class="sql-meta">${s.access_token?'Checking cloud connection…':'Your progress remains saved locally until you sign in.'}</div></div>`}
function dqHeaders(token){return {'Content-Type':'application/json','apikey':DQ_SUPABASE_KEY,'Authorization':'Bearer '+token}}
function dqLocal(){let legacy={};try{legacy=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){}return {legacy,practice:v5data}}
function dqMerge(a,b){a=a||{};b=b||{};let out={...a,...b};let la=a.legacy||{},lb=b.legacy||{};out.legacy={...la,...lb,xp:Math.max(Number(la.xp)||0,Number(lb.xp)||0),completed:[...new Set([...(la.completed||[]),...(lb.completed||[])])],studyNotes:{...(la.studyNotes||{}),...(lb.studyNotes||{})}};let pa=a.practice||{},pb=b.practice||{},attempts={...(pa.attempts||{})};for(let [id,v] of Object.entries(pb.attempts||{})){let old=attempts[id]||{};attempts[id]={...old,...v,tries:Math.max(old.tries||0,v.tries||0),correct:!!(old.correct||v.correct),xpAwarded:!!(old.xpAwarded||v.xpAwarded),draft:(v.updatedAt||0)>=(old.updatedAt||0)?(v.draft??old.draft):(old.draft??v.draft)}}out.practice={...pa,...pb,attempts,bookmarks:[...new Set([...(pa.bookmarks||[]),...(pb.bookmarks||[])])]};return out}
function dqApply(payload){if(payload?.legacy)localStorage.setItem(KEY,JSON.stringify(payload.legacy));if(payload?.practice){v5data={...v5data,...payload.practice};v5saveLocalOnly()} }
function v5saveLocalOnly(){localStorage.setItem(V5KEY,JSON.stringify(v5data))}
async function dqFetchCloud(){let s=v5sess();if(!s.access_token)throw Error('Please sign in first.');let r=await fetch(DQ_SUPABASE_URL+'/rest/v1/dataquest_progress?select=progress&user_id=eq.'+encodeURIComponent(s.user.id),{headers:dqHeaders(s.access_token)});if(!r.ok)throw Error(await r.text());let rows=await r.json();return rows.length?(rows[0].progress||{}):null}
async function v5cloud(mode='sync'){try{let s=v5sess();if(!s.access_token)throw Error('Sign in to enable cloud sync.');let remote=await dqFetchCloud(),merged=dqMerge(remote,dqLocal());dqApply(merged);let payload={user_id:s.user.id,progress:merged,updated_at:new Date().toISOString()};let r=await fetch(DQ_SUPABASE_URL+'/rest/v1/dataquest_progress?on_conflict=user_id',{method:'POST',headers:{...dqHeaders(s.access_token),'Prefer':'resolution=merge-duplicates,return=minimal'},body:JSON.stringify(payload)});if(!r.ok)throw Error(await r.text());dqLastSync=Date.now();dqSyncPending=false;v5msg('All caught up · progress synced automatically.');return true}catch(e){dqSyncPending=true;v5msg('Sync pending: '+e.message+'. Your changes are safe on this device and will retry when online.');return false}}
function dqScheduleSync(){if(!v5sess().access_token)return;dqSyncPending=true;clearTimeout(dqSyncTimer);dqSyncTimer=setTimeout(async()=>{if(dqSyncBusy)return;dqSyncBusy=true;try{await v5cloud('sync')}finally{dqSyncBusy=false;if(dqSyncPending&&navigator.onLine)dqScheduleSync()}},1200)}
async function v5auth(action){try{if(action==='logout'){localStorage.removeItem(DQ_SESSION);v5msg('Signed out on this device. Local progress remains on this device.');render();return}let email=document.getElementById('sbemail')?.value.trim(),password=document.getElementById('sbpass')?.value;if(!email||!password)throw Error('Enter your email and password.');let path=action==='signup'?'/auth/v1/signup':'/auth/v1/token?grant_type=password';let r=await fetch(DQ_SUPABASE_URL+path,{method:'POST',headers:{'Content-Type':'application/json','apikey':DQ_SUPABASE_KEY},body:JSON.stringify({email,password})}),d=await r.json();if(!r.ok)throw Error(d.msg||d.message||d.error_description||'Authentication failed');if(d.access_token){localStorage.setItem(DQ_SESSION,JSON.stringify(d));await v5cloud('sync');render()}else v5msg('Account created. Check your email to confirm the account, then sign in.')}catch(e){v5msg('Error: '+e.message)}}
// Automatically sync every existing core-progress save and every interview save.
const dqOriginalSave=save;save=function(){dqOriginalSave();dqScheduleSync()};
const dqOriginalV5Save=v5save;v5save=function(){dqOriginalV5Save();dqScheduleSync()};
window.addEventListener('online',()=>{if(dqSyncPending)dqScheduleSync()});
window.addEventListener('focus',()=>{let s=v5sess();if(s.access_token&&navigator.onLine&&Date.now()-dqLastSync>60000)v5cloud('sync')});
'''
s=s[:start]+new+s[end:]
p.write_text(s)
# Update version labels and service worker cache version
p=Path('/mnt/data/dqv6work/index.html'); h=p.read_text().replace('MYSQL ACADEMY · V5','MYSQL ACADEMY · V6').replace('V5 adds 150 interview challenges, performance analytics and optional cloud sync.','V6 adds automatic account-based cloud sync across devices, alongside 150 interview challenges and performance analytics.')
h=h.replace('<script src="v5.js"></script>','<script src="v5.js"></script>')
p.write_text(h)
p=Path('/mnt/data/dqv6work/sw.js'); w=p.read_text().replace("const CACHE='dataquest-v5-shell'","const CACHE='dataquest-v6-shell'")
p.write_text(w)
p=Path('/mnt/data/dqv6work/manifest.webmanifest'); m=p.read_text().replace('DataQuest V5','DataQuest V6'); p.write_text(m)
