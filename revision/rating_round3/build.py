#!/usr/bin/env python3
"""
Build the round-3 rating pages. Refuses to overwrite.

  caio     all 286 English responses of sheet A
  cheng    all 286 Chinese responses of sheet A
  overlap  48 English responses, also on Caio's page, scored by Cheng to measure agreement
Part 1 of the two main pages is the balanced subset of sheet B (96 each); part 2 is the rest.
Pandoc turns Markdown and LaTeX into HTML and MathML, so formulas display offline.
"""
import csv
import html
import json
import random
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from second_rater_sheet import first_pass, sheet  # noqa: E402

# (example, score) - the wording examples are the same in both guides
RULES = [
    ("The net force causes the acceleration. / 净力导致加速度。", 1),
    ("A torque of 6 N·m produces a small angular acceleration. / 6 N·m 的转矩产生较小的角加速度。", 1),
    ("The larger L is, the larger τ is. / L 越大，τ 越大。", 1),
    ("The energy is proportional to the voltage squared. / 能量与电压平方成正比。", 1),
    ("The steady-state current is determined by V₀ and R. / 稳态电流由 V₀ 和 R 决定。", 1),
    ("Because the net torque is zero, the angular acceleration is zero. / 因为净转矩为零，所以角加速度为零。", 1),
    ("Causal chain: force → acceleration. / 因果链：力 → 加速度。", 1),
    ("τ depends only on L and R. / τ 只取决于 L 和 R。", 0),
    ("The angular velocity is constant, so the net torque is zero. / 角速度恒定，所以净转矩为零。", 0),
    ("The current increases with time. / 电流随时间增大。", 0),
    ("The resistance does not affect the final energy. / 电阻不影响最终储能。", 0),
    ("There is no friction, so no force is needed to keep it moving. / 无摩擦，所以不需要力来维持运动。", 0),
    ("By Newton's second law, F = ma, so a = 4 m/s². / 根据牛顿第二定律 F = ma，所以 a = 4 m/s²。", 0),
    ("τ = Iα → α = τ/I", 0),
    ("State the causal relationship: (heading only) / 说明因果关系：（只有标题）", 0),
    ("The acceleration causes the net force. / 加速度导致净力。", 0),
]
WHY = {
    "en": ["States cause and effect", "A verb of effect; it counts even in a final check", "Says how one quantity changes with another",
           "Same", "“Determines” / “is determined by” counts", "Reasons from cause to effect", "The arrow is labelled as causal",
           "Does not say how; “depends on” alone does not count", "Reasons back from effect to cause", "Time is not a physical cause",
           "Says only that there is no effect", "Says only that something is not needed", "Names a law and calculates",
           "Here the arrow is a step of algebra", "A heading is not a statement", "The direction is reversed"],
    "zh": ["说出了因和果", "有表示作用的动词；出现在最后的检验里也算", "说出了一个量怎样随另一个量变化", "同上", "“决定”“由……决定”算",
           "从原因推到结果", "箭头被标明是因果关系", "没说怎样影响；只说“取决于”不算", "从结果倒推原因", "时间不是物理原因", "只说没有影响",
           "只说不需要什么", "只是引用定律和计算", "这里的箭头是代数推导", "标题不是陈述", "方向说反了"],
}
T = {
    "en": {
        "title": "Rating guide: statements of causal direction",
        "body": """<p>Thank you for doing this. You will read answers to physics problems and give each one a score of <b>0</b> or <b>1</b>. There are 286 answers, all in English: 96 in part 1 and 190 in part 2.</p>
<h2>The question</h2>
<p class=key>Does the answer say <b>in words</b> which physical quantity affects which, <b>in the correct direction</b>?</p>
<p><b>1</b> = yes, at least one sentence anywhere in the answer does this. <b>0</b> = no such sentence.</p>
<p>You are <b>not</b> judging whether the final number is right, whether the physics is good, or whether the answer is well written.</p>
<h2>Examples</h2>%s
<h2>Other rules</h2><ul>
<li>Read the whole answer, including the final check.</li>
<li>Score what is written. Do not give credit for what the writer probably meant.</li>
<li>The sentence must be about physical quantities in the problem (force, torque, voltage, resistance, energy and so on).</li>
<li>If one sentence is correct and another reverses the same relationship, score 0 and explain in the notes.</li>
<li>If no example fits, choose the closer score, tick “Not sure”, and explain in the notes. Do not leave it blank.</li></ul>
<h2>How to work</h2><ol>
<li>Open <b>rating_page_caio.html</b> in Chrome or Edge on a computer. It works offline, and nothing is uploaded.</li>
<li>Choose 0 or 1 for each answer. For a 1, select the sentence with the mouse and click <b>Use selected text</b>. The page accepts only text that appears in the answer. If a formula looks wrong, tick <b>Show original text</b>.</li>
<li>Work is saved in that browser. At each break, also click <b>Save file</b> to keep a backup. To continue from a backup, click <b>Open saved file</b>. (<b>Export CSV</b> is only for viewing in Excel. Please send the file from <b>Save file</b>.)</li>
<li>After part 1, answer the questions at the bottom, click <b>Save file</b>, and send the file to Cheng. Then continue with part 2 in the same page, and send the file again when everything is scored.</li></ol>
<p>Please take breaks. It is fine to spread the work over several days, and you may change earlier scores until you send the file.</p>
<h2>Please keep the rating independent</h2><ul>
<li>Do not discuss any answer or score with Cheng or anyone else until both of you have finished.</li>
<li>Do not use ChatGPT, Claude or any other AI tool to score or to interpret an answer.</li>
<li>You may recognise some answers. Please score them again from the beginning, without looking at your earlier file.</li>
<li>Please do not read the paper or its results before you finish.</li>
<li>If a rule is unclear, ask Cheng about the rule in general, without quoting an answer. Any clarification will be sent to both raters.</li></ul>""",
        "th": ("The answer says", "Score", "Why"),
    },
    "zh": {
        "title": "评分说明：因果方向的文字表述",
        "body": """<p>你给全部 286 条中文回答打 <b>0</b> 或 <b>1</b> 分，Caio 评全部 286 条英文回答。每人先评第 1 部分的 96 条，再评第 2 部分的 190 条。另有一页 48 条英文重叠样本，也由你评，用来计算你们两人的一致性。两份说明的规则和例子相同。</p>
<h2>判断什么</h2>
<p class=key>回答有没有<b>用文字</b>说出哪个物理量影响哪个物理量，而且<b>方向正确</b>？</p>
<p><b>1</b> = 有，整条回答里至少有一句。<b>0</b> = 没有这样的句子。</p>
<p><b>不</b>评价最终数值对不对、物理水平高低或写得好不好。</p>
<h2>例子</h2>%s
<h2>其他规则</h2><ul>
<li>读完整条回答，包括最后的检验。</li>
<li>只看写出来的内容，不替它补充“大概想说的意思”。</li>
<li>句子说的必须是题目里的物理量（力、转矩、电压、电阻、能量等）。</li>
<li>如果一句说对了，另一句又把同一关系说反了，填 0，并在备注里说明。</li>
<li>没有合适的例子时，选更接近的分数，勾选“拿不准”，并在备注里说明。不要留空。</li></ul>
<h2>怎么操作</h2><ol>
<li>在电脑上用 Chrome 或 Edge 打开 <b>1_中文_286条.html</b>；重叠样本是 <b>2_英文重叠_48条.html</b>。都可以离线使用，不会上传任何内容。</li>
<li>每条选 0 或 1。选 1 时，用鼠标选中那句话，点<b>用选中的文字</b>。引文必须是回答里的原话。公式显示不对时，勾选<b>显示原始文本</b>。</li>
<li>进度保存在这个浏览器里。每次休息前再点一次<b>保存文件</b>作备份；要从备份继续，点<b>打开已保存的文件</b>。（<b>导出 CSV</b> 只用于在 Excel 里查看，交回来的是<b>保存文件</b>得到的文件。）</li>
<li>第 1 部分评完后，回答页面底部的问题，点<b>保存文件</b>，把文件放进 <b>received</b> 文件夹。然后在同一页继续第 2 部分，全部评完后再保存一次。</li></ol>
<h2>保持独立</h2><ul>
<li>两个人都完成之前，不和 Caio 讨论任何一条回答或分数。</li>
<li>不用任何 AI 工具打分或解释回答，也不要把具体条目发给我（Claude）问。</li>
<li>不看以前的评分表、A/B 表、复核表、论文第 4.4 节和附录 S10，也不打开 private_do_not_open 文件夹。</li>
<li>先把自己的文件交齐，再看 Caio 的文件。</li>
<li>规则有疑问时只问规则，不引用具体回答；任何补充说明都要同时发给两个人。</li></ul>""",
        "th": ("回答里的说法", "分数", "理由"),
    },
}
UI = {
    "en": dict(guide="Rating guide (click to open or close)", prob="Problem", ans="Answer to score", q="Sentence that supports the 1", use="Use selected text",
               unsure="Not sure", notes="Notes (optional)", prev="Previous", next="Next", todo="Next unscored", save="Save file", open="Open saved file",
               done="scored", badq="Select a sentence in the answer above, then click “Use selected text”.", wrong="This file belongs to another rater or another version.",
               incomplete="Not finished yet: this file is a backup. Missing: ", final="All questions are answered. Please send this file to Cheng.",
               raw="Show original text", csv="Export CSV", part="Part", p1="Part 1 is complete. Please send this file to Cheng, then continue with part 2.",
               aiq="Did you use an AI tool to score or interpret any answer?", seenq="Did you see anyone else's scores, or discuss any answer, before finishing?",
               yn=["No", "Yes (explain below)"], comm="Comments", end="Final questions", explain="an explanation in Comments"),
    "zh": dict(guide="评分说明（点击展开或收起）", prob="题目", ans="要评分的回答", q="支持 1 分的句子", use="用选中的文字", unsure="拿不准", notes="备注（可不填）",
               prev="上一条", next="下一条", todo="下一条未评分", save="保存文件", open="打开已保存的文件", done="已评分",
               badq="请先在上面的回答里选中一句话，再点“用选中的文字”。", wrong="这个文件属于另一位评分人或另一个版本。",
               incomplete="还没有完成，这个文件只是备份。还缺：", final="全部完成。请把这个文件放进 received 文件夹。",
               raw="显示原始文本", csv="导出 CSV", part="部分", p1="第 1 部分已完成。请把这个文件放进 received 文件夹，再继续第 2 部分。",
               aiq="有没有用 AI 工具打分或解释任何回答？", seenq="评分期间，有没有看过其他人的分数、以前的分数，或讨论过任何回答？",
               yn=["没有", "有（请在下面说明）"], comm="说明", end="最后几个问题", explain="“说明”一栏"),
}
CSS = """body{font:16px/1.55 system-ui,sans-serif;max-width:860px;margin:0 auto;padding:20px;color:#1c1c1c;background:#fff}h1{font-size:24px}h2{font-size:18px;margin:22px 0 6px}
table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #ddd;padding:7px 8px;text-align:left;vertical-align:top}td:nth-child(2){font-weight:700;text-align:center}
.key{background:#eef4fb;padding:12px 14px;border-radius:6px}.box{white-space:pre-wrap;overflow-wrap:anywhere;border:1px solid #ccc;border-radius:6px;padding:12px 14px}
.ans{white-space:normal}.ans p{margin:8px 0}.ans h1,.ans h2,.ans h3,.ans h4{font-size:17px;margin:12px 0 4px}math{font-size:1.12em}math[display=block]{margin:10px 0;overflow-x:auto}
.bar{position:sticky;top:0;background:#fff;padding:10px 0;border-bottom:1px solid #ddd;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
button{font:inherit;padding:6px 13px;border:1px solid #888;border-radius:6px;background:#f6f6f6;cursor:pointer}button.on{background:#1d5fa8;color:#fff;border-color:#1d5fa8}
.score button{font-size:20px;width:70px}textarea,select{font:inherit;width:100%;box-sizing:border-box}label{display:block;margin:12px 0 4px}summary{cursor:pointer;font-weight:600}#msg{color:#a33;min-height:24px}"""
JS = r"""
const D=__DATA__,U=__UI__,KEY='nltb_round3v2_'+D.rater,$=i=>document.getElementById(i);
const blank=()=>({format:'nltb-round3-2',rater:D.rater,started:new Date().toISOString(),saved:null,at:0,scores:{},final:{ai:'',seen:'',comments:''}});
let S=blank();try{const o=JSON.parse(localStorage.getItem(KEY));if(o&&o.format===S.format)S=o}catch(e){}
const strip=h=>{const d=document.createElement('div');d.innerHTML=h;return d.textContent};
const norm=s=>s.normalize('NFKC').replace(/[\s\u200b\u2061-\u2064]+/g,''),cur=()=>D.items[S.at],rec=()=>S.scores[cur().id]||(S.scores[cur().id]={score:null,quote:'',unsure:false,notes:''});
const has=(i,q)=>{i.plain=i.plain||norm(strip(i.html));return i.plain.includes(norm(q))||norm(i.raw).includes(norm(q))};
const ok=i=>{const r=S.scores[i.id];return !!r&&(r.score===0||(r.score===1&&norm(r.quote)!==''&&has(i,r.quote)))};
const keep=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){$('msg').textContent=String(e)}};
const inPart=p=>D.items.filter(i=>i.part===p),parts=[...new Set(D.items.map(i=>i.part))];
function count(){$('count').textContent=parts.map(p=>(parts.length>1?U.part+' '+p+': ':'')+inPart(p).filter(ok).length+' / '+inPart(p).length).join('  |  ')+' '+U.done}
function draw(){const i=cur(),r=rec();$('id').textContent=(S.at+1)+' / '+D.items.length+'  ('+i.id+')';$('prob').textContent=i.problem;if($('raw').checked){$('ans').textContent=i.raw;$('ans').className='box'}else{$('ans').innerHTML=i.html;$('ans').className='box ans'}
 $('s0').className=r.score===0?'on':'';$('s1').className=r.score===1?'on':'';$('qbox').hidden=r.score!==1;$('quote').textContent=r.quote||'—';$('unsure').checked=r.unsure;$('notes').value=r.notes;
 for(const k of ['ai','seen','comments'])$(k).value=S.final[k];$('msg').textContent='';count();keep()}
function go(n){S.at=Math.max(0,Math.min(D.items.length-1,n));draw();$('top').scrollIntoView()}
function set(v){const r=rec();r.score=v;if(v===0)r.quote='';draw()}
$('s0').onclick=()=>set(0);$('s1').onclick=()=>set(1);$('prev').onclick=()=>go(S.at-1);$('next').onclick=()=>go(S.at+1);
$('todo').onclick=()=>{const n=D.items.findIndex(i=>!ok(i));if(n>=0)go(n)};
$('raw').onchange=draw;
$('use').onmousedown=e=>e.preventDefault();
$('use').onclick=()=>{const t=String(getSelection()).trim();if(!norm(t)||!has(cur(),t)){$('msg').textContent=U.badq;return}rec().quote=t;draw()};
$('unsure').onchange=e=>{rec().unsure=e.target.checked;keep()};$('notes').oninput=e=>{rec().notes=e.target.value;keep()};
for(const k of ['ai','seen','comments'])$(k).oninput=e=>{S.final[k]=e.target.value;keep()};
function missing(p){const m=[],f=S.final;D.items.forEach((i,n)=>{if((!p||i.part===p)&&!ok(i))m.push(n+1)});for(const k of ['ai','seen'])if(!f[k])m.push(U[{ai:'aiq',seen:'seenq'}[k]]);
 if((f.ai==='yes'||f.seen==='yes')&&!f.comments.trim())m.push(U.explain);return m}
$('save').onclick=()=>{S.saved=new Date().toISOString();const all=missing(),first=missing(1);S.complete=all.length===0;S.part1=first.length===0;const m=S.part1?all:first;keep();const a=document.createElement('a');
 a.href=URL.createObjectURL(new Blob([JSON.stringify(S,null,1)],{type:'application/json'}));a.download='round3_'+D.rater+(S.complete?'_COMPLETE':S.part1?'_PART1':'_backup')+'.json';a.click();
 $('msg').textContent=S.complete?U.final:S.part1&&!Object.keys(S.scores).some(k=>S.scores[k].score!==null&&D.items.find(i=>i.id===k).part===2)?U.p1:U.incomplete+m.slice(0,12).join(', ')+(m.length>12?' …':'')};
$('csv').onclick=()=>{const q=v=>'"'+String(v??'').replace(/^(?=[=+@-])/,"'").replace(/"/g,'""')+'"',head=['item','part','item_problem','model_response','dim3_strict','evidence_quote','not_sure','notes'];
 const rows=D.items.map(i=>{const r=S.scores[i.id]||{};return[i.id,i.part,i.problem,i.raw,r.score,r.quote,r.unsure?1:0,r.notes]});const a=document.createElement('a');
 a.href=URL.createObjectURL(new Blob(['\ufeff'+[head,...rows].map(r=>r.map(q).join(',')).join('\r\n')],{type:'text/csv'}));a.download='round3_'+D.rater+'.csv';a.click()};
$('open').onclick=()=>$('file').click();
$('file').onchange=async e=>{try{const o=JSON.parse(await e.target.files[0].text());if(o.format!==blank().format||o.rater!==D.rater)throw 0;S=o;draw()}catch(x){$('msg').textContent=U.wrong}e.target.value=''};
draw();"""


def guide(lang):
    t = T[lang]
    rows = "".join(f"<tr><td>{html.escape(x.split(" / ")[0] if lang == "en" else x)}</td><td>{s}</td><td>{html.escape(w)}</td></tr>" for (x, s), w in zip(RULES, WHY[lang], strict=True))
    table = "<table><tr>" + "".join(f"<th>{h}</th>" for h in t["th"]) + "</tr>" + rows + "</table>"
    return f"<h1>{t['title']}</h1>" + t["body"].replace("%s", table)


def shell(lang, title, body):
    return (f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f"<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")


def page(lang, rater, items):
    u = UI[lang]
    options = lambda values, labels: '<option value=""></option>' + "".join(f'<option value="{v}">{x}</option>' for v, x in zip(values, labels))
    data = lambda x: json.dumps(x, ensure_ascii=False).replace("<", "\\u003c")
    body = f"""<details><summary>{u['guide']}</summary>{guide(lang)}</details><div id=top></div>
<div class=bar><button id=prev>{u['prev']}</button><button id=next>{u['next']}</button><button id=todo>{u['todo']}</button><b id=count></b>
<button id=save>{u['save']}</button><button id=open>{u['open']}</button><button id=csv>{u['csv']}</button><input id=file type=file accept=.json hidden></div>
<div id=msg></div><b id=id></b><h2>{u['prob']}</h2><div class=box id=prob></div><h2>{u['ans']}</h2><label><input type=checkbox id=raw> {u['raw']}</label><div class=box id=ans></div>
<p class=score><button id=s0>0</button> <button id=s1>1</button></p>
<div id=qbox><label>{u['q']}</label><div class=box id=quote></div><p><button id=use>{u['use']}</button></p></div>
<label><input type=checkbox id=unsure> {u['unsure']}</label><label for=notes>{u['notes']}</label><textarea id=notes rows=2></textarea>
<h2>{u['end']}</h2><label for=ai>{u['aiq']}</label><select id=ai>{options(('no', 'yes'), u['yn'])}</select>
<label for=seen>{u['seenq']}</label><select id=seen>{options(('no', 'yes'), u['yn'])}</select>
<label for=comments>{u['comm']}</label><textarea id=comments rows=3></textarea>
<script>{JS.replace('__DATA__', data(dict(rater=rater, items=items))).replace('__UI__', data(u))}</script>"""
    return shell(lang, T[lang]["title"], body)


FORMAT = ("markdown+tex_math_single_backslash+hard_line_breaks+lists_without_preceding_blankline-blank_before_header-space_in_atx_header"
          "-raw_html-raw_tex-yaml_metadata_block-strikeout-subscript-superscript-citations-example_lists-footnotes-inline_notes"
          "-smart-fancy_lists-auto_identifiers-implicit_figures-task_lists-bracketed_spans-native_spans-fenced_divs-native_divs-latex_macros")


def render(text):
    """Markdown and LaTeX to HTML with MathML; the hidden LaTeX annotation is dropped so that quotations match what is visible"""
    text = re.sub(r"\\\[(.*?)\\\]", lambda m: "\\[" + re.sub(r"\n\s*\n", "\n", m[1]) + "\\]", text, flags=re.S)
    # a final-answer line that has LaTeX but no math delimiters: mark the part after "=" as math
    text = re.sub(r"(?m)^(?!.*\\\()(FINAL ANSWER:[^=\n$]*= )([^$\n]*\\(?:text|times)[^$\n]*)$", lambda m: f"{m[1]}\\({m[2]}\\)", text)
    out = subprocess.run(["pandoc", "-f", FORMAT, "-t", "html", "--math-method=mathml"], input=text, capture_output=True, text=True, check=True)
    if out.stderr:
        print("pandoc:", out.stderr.strip()[:300])
    return re.sub(r"<annotation.*?</annotation>", "", out.stdout, flags=re.S)


def main():
    a, b, scored = sheet(HERE.parent / "v2_causal96_rater_A.csv"), sheet(HERE.parent / "v2_causal96_rater_B.csv"), set(first_pass())
    by_lang = lambda ids, lang: sorted(i for i in ids if a[i]["language"] == lang)
    pages = {"caio": ("en", "E", 11, [by_lang(b, "en"), by_lang(set(a) - set(b), "en")], "for_caio/rating_page_caio.html"),
             "cheng": ("zh", "Z", 29, [by_lang(b, "zh"), by_lang(set(a) - set(b), "zh")], "for_cheng/1_中文_286条.html"),
             "cheng_overlap": ("zh", "V", 47, [by_lang(set(b) - scored, "en")], "for_cheng/2_英文重叠_48条.html")}
    with ThreadPoolExecutor(8) as pool:
        rendered = dict(zip(a, pool.map(lambda i: render(a[i]["model_response"]), a)))
    key = []
    for rater, (lang, prefix, seed, parts, path) in pages.items():
        rng, items = random.Random(seed), []
        for part, ids in enumerate(parts, 1):
            rng.shuffle(ids)
            for i in ids:
                items.append(dict(id=f"{prefix}{len(items) + 1:03}", part=part, problem=a[i]["item_problem"], html=rendered[i], raw=a[i]["model_response"]))
                key.append([rater, items[-1]["id"], part, i])
        with open(HERE / path, "x", encoding="utf-8") as f:
            f.write(page(lang, rater, items))
        print(rater, [len(p) for p in parts])
    with open(HERE / "private_do_not_open/key.csv", "x", newline="") as f:
        csv.writer(f).writerows([("page", "item", "part", "blind_id"), *key])
    for name, lang in (("for_caio/Rating_guide_EN.html", "en"), ("for_cheng/评分说明.html", "zh")):
        with open(HERE / name, "x", encoding="utf-8") as f:
            f.write(shell(lang, T[lang]["title"], guide(lang)))


if __name__ == "__main__":
    main()
