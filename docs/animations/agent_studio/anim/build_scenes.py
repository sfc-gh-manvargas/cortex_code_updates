"""Writes the four agent_studio animation scenes. Each scene keeps its beats in a TIMING block."""
import json, pathlib

HERE = pathlib.Path(__file__).parent
MARK = (HERE / "mark.svg.txt").read_text()

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1280,height=720">
<title>{title}</title><link rel="stylesheet" href="brand.css"><link rel="stylesheet" href="scene.css">
<style>{css}</style></head><body>
<main id="stage" data-width="1280" data-height="720" data-fps="30"><div id="content">
<div class="abs" data-in="head" style="left:72px; top:52px;"><div class="eyebrow">{eyebrow}</div>
<div class="display title" style="margin-top:10px;">{headline}</div></div>
<div class="abs coco" data-in="head" style="right:72px; top:58px;">{mark}<span>CoCo · /agent-studio</span></div>
{body}
</div></main>
<script src="engine.js"></script>
<script>
  // ===== TIMING: every beat lives here, in seconds. Retime the clip by editing only this block. =====
  const DURATION = {duration};
  const OUTRO = 0.7;
  const BEATS = {beats};
  // ===== /TIMING =====
  setupScene(DURATION, OUTRO, BEATS);
</script>
<script src="review.js"></script>
</body></html>"""


def write(name, title, eyebrow, headline, body, beats, duration, css=""):
    html = PAGE.format(title=title, eyebrow=eyebrow, headline=headline, body=body, css=css, mark=MARK,
                       duration=duration, beats=json.dumps(beats, indent=4).replace("\n", "\n  "))
    (HERE / f"{name}.html").write_text(html)


# 01 — GPA: the metrics judge every stage of the agent's loop.
write("01-gpa", "GPA metrics", "Cortex Agent evaluations",
      "Judge every step, <b>not just the answer</b>",
      """
<svg class="abs" style="left:0; top:0;" width="1280" height="720">
  <defs><marker id="ah" markerWidth="12" markerHeight="12" refX="9" refY="6" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="#29B5E8"/></marker></defs>
  <path data-draw="arrow1" d="M392,330 L522,330" stroke="#29B5E8" stroke-width="5" fill="none" marker-end="url(#ah)"/>
  <path data-draw="arrow2" d="M758,330 L888,330" stroke="#29B5E8" stroke-width="5" fill="none" marker-end="url(#ah)"/>
  <path data-draw="arrow3" d="M1010,412 C900,520 380,520 270,418" stroke="#11567F" stroke-width="5" fill="none" stroke-dasharray="0" marker-end="url(#ah)"/>
</svg>
<div class="abs panel node" data-in="goal" style="left:150px; top:270px;">GOAL<span>user question</span></div>
<div class="abs panel node" data-in="plan" style="left:530px; top:270px;">PLAN<span>tools chosen</span></div>
<div class="abs panel node" data-in="action" style="left:900px; top:270px;">ACTION<span>tools run</span></div>
<div class="abs pill solid" data-in="tsa" style="left:330px; top:214px;">Tool selection</div>
<div class="abs pill solid" data-in="tea" style="left:702px; top:214px;">Tool execution</div>
<div class="abs pill" data-in="ac" style="left:530px; top:452px; background:#11567F; color:#fff;">Answer correctness</div>
<div class="abs" data-in="lc" style="left:150px; top:560px; width:980px;">
  <div class="track" style="height:12px;"><div class="fill" data-bar="lcBar" data-to="100"></div></div>
  <div style="display:flex; justify-content:space-between; margin-top:12px;">
    <span class="pill" style="height:40px;">Logical consistency · whole loop, no ground truth needed</span>
    <span class="pill" style="height:40px;">+ custom metrics</span></div>
</div>""",
      {"head": 0.2, "goal": 0.8, "arrow1": 1.3, "tsa": 1.5, "plan": 1.7, "arrow2": 2.3, "tea": 2.5, "action": 2.7,
       "arrow3": 3.4, "ac": 3.8, "lc": 4.6, "lcBar": 4.7}, 8.5,
      css=".node{width:230px;height:120px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:var(--display);font-weight:900;font-size:40px;color:#11567F;}"
          ".node span{font-family:var(--body);font-weight:600;font-size:20px;color:#5b6b7c;margin-top:6px;text-transform:none;}")

# 02 — investigate-cortex-agent-evals: status, summary, diagnosis.
ROWS = [("bar1", "Answer correctness", 62), ("bar2", "Logical consistency", 88), ("bar3", "Tool selection", 75)]
bars = "".join(f"""<div style="margin-top:18px;"><div style="display:flex;justify-content:space-between;font-size:22px;font-weight:600;">
<span>{n}</span><span class="mono">0.{v}</span></div><div class="track" style="margin-top:8px;"><div class="fill" data-bar="{b}" data-to="{v}"></div></div></div>"""
               for b, n, v in ROWS)
write("02-investigate", "investigate-cortex-agent-evals", "Sub-skill · investigate-cortex-agent-evals",
      "Read the run. <b>Find the cause.</b>",
      f"""
<div class="abs panel" data-in="prompt" style="left:72px; top:190px; width:520px; height:96px; padding:0 26px; display:flex; align-items:center;">
  <span style="font-size:24px;" data-type="typing" data-text="How did my last eval run on SALES_AGENT do?"></span></div>
<div class="abs panel" data-in="status" style="left:72px; top:310px; width:520px; padding:22px 26px;">
  <div class="label">Run status · opt_baseline</div>
  <div class="kv"><span>Records evaluated</span><b class="mono">20</b></div>
  <div class="kv"><span>Metrics computed</span><b class="mono">3</b></div>
  <div class="kv"><span>Failed scores</span><b class="mono" style="color:#11567F;">2</b></div>
</div>
<div class="abs panel" data-in="summary" style="left:632px; top:190px; width:576px; padding:22px 28px 28px;">
  <div class="label">Per-metric summary</div>{bars}</div>
<div class="abs pill" data-in="f1" style="left:632px; top:478px;">Config · role lacks judge-model access → 0 scores</div>
<div class="abs pill" data-in="f2" style="left:632px; top:534px;">Data · 3 rows with vague ground truth</div>
<div class="abs pill solid" data-in="f3" style="left:632px; top:590px;">Agent · wrong tool on 4 rows → optimize</div>
<div class="abs note" data-in="f3" style="left:72px; top:640px;">Illustrative run. Numbers are examples.</div>""",
      {"head": 0.2, "prompt": 0.6, "typing": 0.9, "typingEnd": 2.2, "status": 2.5, "summary": 3.1, "bar1": 3.4,
       "bar2": 3.6, "bar3": 3.8, "f1": 4.8, "f2": 5.3, "f3": 5.8}, 9.5,
      css=".kv{display:flex;justify-content:space-between;font-size:24px;margin-top:14px;}")

# 03 — optimize-cortex-agent: the six-phase loop lifts answer correctness.
PH = [("p1", "Baseline"), ("p2", "Improve instructions"), ("p3", "Overfit check"), ("p4", "Generalize + re-eval")]
phases = "".join(f'<div class="abs pill {"solid" if i in (0,1,3) else ""}" data-in="{b}" style="left:{72+i*290}px; top:196px;">{i+1} · {n}</div>'
                 for i, (b, n) in enumerate(PH))
write("03-optimize", "optimize-cortex-agent", "Sub-skill · optimize-cortex-agent",
      "Evaluate. Improve. <b>Generalize.</b>",
      f"""{phases}
<div class="abs panel" data-in="chart" style="left:72px; top:280px; width:700px; height:340px; padding:24px 30px;">
  <div class="label">Mean answer correctness</div>
  <div style="position:relative; height:250px; margin-top:16px;">
    <div class="thr" style="bottom:192px;"><span>0.70 target</span></div>
    <div class="thr" style="bottom:211px;"><span>0.80 target</span></div>
    <div class="col" style="left:20px;"><div class="cb" data-in="c1" style="height:113px;"></div><span>baseline<br><b class="mono">0.58</b></span></div>
    <div class="col" style="left:190px;"><div class="cb" data-in="c2" style="height:144px;"></div><span>improved<br><b class="mono">0.74</b></span></div>
    <div class="col" style="left:360px;"><div class="cb ink" data-in="c3" style="height:163px;"></div><span>generalized<br><b class="mono">0.84</b></span></div>
  </div></div>
<div class="abs panel" data-in="cats" style="left:812px; top:280px; width:396px; padding:24px 26px;">
  <div class="label">Failures split</div>
  <div class="cat"><b>A</b> Agent instructions → fixed in the loop</div>
  <div class="cat"><b>B</b> Semantic view / SQL → handed off</div></div>
<div class="abs panel" data-in="guard" style="left:812px; top:500px; width:396px; padding:20px 26px; font-size:22px; line-height:1.35;">
  Only <span class="mono">instructions.*</span> change. Each edit saves a new <span class="mono">VERSION$N</span>.</div>
<div class="abs note" data-in="c3" style="left:72px; top:680px;">Targets from the skill. Scores are examples.</div>""",
      {"head": 0.2, "p1": 0.7, "c1": 1.1, "cats": 1.8, "p2": 2.6, "c2": 3.0, "p3": 3.8, "p4": 4.5, "c3": 4.9,
       "guard": 5.6}, 9.5,
      css=".thr{position:absolute;left:0;right:0;border-top:2px dashed rgba(17,86,127,.35);}"
          ".thr span{position:absolute;right:0;top:-26px;font-size:18px;color:#5b6b7c;}"
          ".col{position:absolute;bottom:0;width:140px;height:100%;}"
          ".cb{position:absolute;bottom:56px;width:140px;border-radius:10px 10px 0 0;background:var(--sf-blue);}"
          ".cb.ink{background:var(--sf-ink);}"
          ".col span{position:absolute;bottom:0;width:140px;text-align:center;font-size:18px;color:#5b6b7c;line-height:1.25;}"
          ".col b{font-size:20px;color:#0b1f33;}"
          ".cat{font-size:22px;margin-top:16px;line-height:1.3;}.cat b{display:inline-block;width:34px;height:34px;border-radius:8px;background:var(--sf-blue);color:#fff;text-align:center;line-height:34px;margin-right:10px;}")

# 04 — Compare runs: no Pass may become a Fail; gate on a range.
Q = [("Q1 revenue by category", "Fail", "Pass", "Pass"), ("Return policy, electronics", "Partial", "Pass", "Pass"),
     ("Top 5 accounts this quarter", "Fail", "Partial", "Pass"), ("Weather in New York (out of scope)", "Pass", "Pass", "Pass")]
rows = "".join(f'<div class="row" data-in="r{i}"><span class="q">{q}</span>' +
               "".join(f'<span class="b {v.lower()}">{v}</span>' for v in vs) + "</div>" for i, (q, *vs) in enumerate(Q))
write("04-compare", "Compare runs", "Validate before you ship",
      "No Pass becomes <b>a Fail</b>",
      f"""
<div class="abs panel" data-in="table" style="left:72px; top:186px; width:1136px; padding:20px 30px 26px;">
  <div class="row hdr"><span class="q label">Input</span><span class="label">Baseline</span><span class="label">Improved</span><span class="label">Generalized</span></div>
  {rows}</div>
<div class="abs pill solid" data-in="check" style="left:72px; top:560px;">✓ 0 regressions · ready for an explicit publish</div>
<div class="abs pill" data-in="range" style="left:72px; top:616px;">Gate CI/CD on the normal range across repeat runs, not one score</div>""",
      {"head": 0.2, "table": 0.7, "r0": 1.2, "r1": 1.6, "r2": 2.0, "r3": 2.4, "check": 3.6, "range": 4.3}, 8.0,
      css=".row{display:grid;grid-template-columns:1fr 170px 170px 170px;align-items:center;gap:12px;height:62px;border-bottom:1px solid rgba(17,86,127,.1);font-size:24px;}"
          ".row.hdr{height:44px;}.b{justify-self:start;padding:6px 16px;border-radius:999px;font-size:20px;font-weight:600;}"
          ".b.pass{background:var(--sf-blue);color:#fff;}.b.partial{background:rgba(41,181,232,.18);color:#11567F;}.b.fail{background:#11567F;color:#fff;}")
print("ok")
