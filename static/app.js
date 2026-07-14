/* Casey – BCG Case Interview Practice */

const S = {
  caseData: null,
  question: null,
  selectedOption: null,
  submitted: false,
  timerInterval: null,
  elapsed: 0,
  durationSecs: 0,
  answers: [],
};

const LETTERS = ['A', 'B', 'C', 'D'];

// ── SCREENS ────────────────────────────────────────────
function show(id) {
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  document.getElementById(id).classList.add('active');
}

// ── LOADING ────────────────────────────────────────────
function loading(msg) {
  const el = document.getElementById('loading');
  document.getElementById('loading-msg').innerHTML = msg;
  el.classList.add('on');
}
function doneLoading() {
  document.getElementById('loading').classList.remove('on');
}

// ── START ──────────────────────────────────────────────
async function startCase() {
  loading('Starting your case...');
  try {
    const r = await fetch('/api/start', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}' });
    const data = await r.json();
    if (data.error) { alert(data.error); doneLoading(); return; }

    S.caseData = data;
    S.answers = [];
    S.elapsed = 0;
    S.durationSecs = data.duration_minutes * 60;

    // Populate situation
    document.getElementById('case-client').textContent = data.client;
    document.getElementById('situation-text').textContent = data.situation;

    // Start timer
    startTimer();

    // Load first question
    await loadQuestion();
    doneLoading();
    show('case-screen');
  } catch (e) {
    alert('Error: ' + e.message + '\n\nMake sure ANTHROPIC_API_KEY is set and the server is running.');
    doneLoading();
  }
}

// ── TIMER ──────────────────────────────────────────────
function startTimer() {
  if (S.timerInterval) clearInterval(S.timerInterval);
  S.elapsed = 0;
  S.timerInterval = setInterval(() => {
    S.elapsed++;
    renderTimer();
  }, 1000);
}

function stopTimer() {
  if (S.timerInterval) clearInterval(S.timerInterval);
}

function renderTimer() {
  const rem = S.durationSecs - S.elapsed;
  const sign = rem < 0 ? '+' : '';
  const abs = Math.abs(rem);
  const m = Math.floor(abs / 60);
  const s = abs % 60;
  const chip = document.getElementById('timer-chip');
  chip.querySelector('.time-text').textContent = sign + m + ':' + String(s).padStart(2, '0');
  chip.classList.remove('warn', 'danger');
  if (rem <= 0) chip.classList.add('danger');
  else if (rem <= 300) chip.classList.add('warn');
}

// ── LOAD QUESTION ──────────────────────────────────────
async function loadQuestion() {
  const r = await fetch('/api/question');
  const q = await r.json();

  if (q.done) {
    // All questions answered — go to grading
    await showResults();
    return;
  }

  S.question = q;
  S.selectedOption = null;
  S.submitted = false;

  renderQuestion(q);
}

function renderQuestion(q) {
  const total = S.caseData.total_questions;

  // Progress
  document.getElementById('progress-label').textContent = `Question ${q.number} of ${total}`;
  const pct = ((q.number - 1) / total) * 100;
  document.getElementById('progress-fill').style.width = pct + '%';

  // Exhibit
  const panel = document.getElementById('exhibit-panel');
  if (q.exhibit) {
    panel.classList.remove('hidden');
    document.getElementById('exhibit-title').textContent = q.exhibit.title;
    document.getElementById('exhibit-table').textContent = q.exhibit.content;
  } else {
    panel.classList.add('hidden');
  }

  // Question card
  document.getElementById('q-number').textContent = `Question ${q.number} of ${total}`;
  document.getElementById('q-type-badge').textContent = q.type === 'mcq' ? 'Multiple Choice' : 'Short Answer';
  document.getElementById('q-type-badge').className = `q-type-badge ${q.type}`;
  document.getElementById('q-prompt').textContent = q.prompt;

  // Body
  const mcqArea = document.getElementById('mcq-area');
  const shortArea = document.getElementById('short-area');

  if (q.type === 'mcq') {
    mcqArea.style.display = 'flex';
    shortArea.style.display = 'none';
    renderOptions(q.options);
  } else {
    mcqArea.style.display = 'none';
    shortArea.style.display = 'flex';
    const ta = document.getElementById('short-textarea');
    ta.value = '';
    ta.disabled = false;
    ta.maxLength = q.char_limit;
    document.getElementById('char-counter').textContent = `0 / ${q.char_limit}`;
  }

  // Feedback area
  const fb = document.getElementById('feedback-reveal');
  fb.classList.remove('visible');

  // Submit button
  const btn = document.getElementById('submit-btn');
  btn.textContent = 'Submit Answer';
  btn.className = 'submit-btn';
  btn.disabled = q.type === 'mcq'; // enabled once option selected
  btn.onclick = submitAnswer;
}

function renderOptions(options) {
  const list = document.getElementById('options-list');
  list.innerHTML = '';
  options.forEach((text, i) => {
    const row = document.createElement('div');
    row.className = 'option-row';
    row.dataset.index = i;
    row.innerHTML = `
      <div class="option-letter">${LETTERS[i]}</div>
      <div class="option-text">${text}</div>
    `;
    row.addEventListener('click', () => selectOption(i));
    list.appendChild(row);
  });
}

function selectOption(i) {
  if (S.submitted) return;
  S.selectedOption = i;
  document.querySelectorAll('.option-row').forEach((row, idx) => {
    row.classList.toggle('selected', idx === i);
  });
  document.getElementById('submit-btn').disabled = false;
}

// ── SUBMIT ─────────────────────────────────────────────
async function submitAnswer() {
  const btn = document.getElementById('submit-btn');
  btn.disabled = true;

  let answer;
  if (S.question.type === 'mcq') {
    if (S.selectedOption === null) return;
    answer = S.selectedOption;
  } else {
    answer = document.getElementById('short-textarea').value.trim();
    if (!answer) { btn.disabled = false; return; }
    loading('Grading your response...');
  }

  try {
    const r = await fetch('/api/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ answer }),
    });
    const result = await r.json();
    doneLoading();

    S.submitted = true;
    S.answers.push(result);

    revealFeedback(result);

    // Change button to Next / Finish
    btn.disabled = false;
    const isLast = !result.has_next;
    btn.textContent = isLast ? 'See My Results →' : 'Next Question →';
    btn.className = 'submit-btn next-btn';
    btn.onclick = isLast ? showResults : loadQuestion;

    // Lock input
    if (S.question.type === 'short') {
      document.getElementById('short-textarea').disabled = true;
    } else {
      document.querySelectorAll('.option-row').forEach(r => {
        r.style.pointerEvents = 'none';
      });
    }
  } catch (e) {
    doneLoading();
    alert('Submit error: ' + e.message);
    btn.disabled = false;
  }
}

function revealFeedback(result) {
  const fb = document.getElementById('feedback-reveal');
  fb.classList.add('visible');

  const resIcon = document.getElementById('result-icon');
  const resLabel = document.getElementById('result-label');
  const resScore = document.getElementById('result-score');
  const fbText = document.getElementById('feedback-text');

  if (result.type === 'mcq') {
    // Color the options
    document.querySelectorAll('.option-row').forEach((row, idx) => {
      row.classList.remove('selected', 'correct', 'incorrect', 'revealed-correct');
      if (idx === result.selected_index && result.is_correct) row.classList.add('correct');
      else if (idx === result.selected_index && !result.is_correct) row.classList.add('incorrect');
      else if (idx === result.correct_index) row.classList.add('revealed-correct');
    });

    if (result.is_correct) {
      resIcon.textContent = '✓';
      resLabel.textContent = 'Correct';
      resLabel.className = 'result-label correct';
    } else {
      resIcon.textContent = '✗';
      resLabel.textContent = 'Incorrect';
      resLabel.className = 'result-label incorrect';
    }
    resScore.textContent = result.is_correct ? '1/1' : '0/1';
    fbText.innerHTML = result.explanation;

  } else {
    const score = result.score;
    const label = score >= 8 ? 'Strong answer' : score >= 6 ? 'Good answer' : score >= 4 ? 'Partial credit' : 'Needs improvement';
    resIcon.textContent = score >= 7 ? '✓' : score >= 4 ? '~' : '✗';
    resLabel.textContent = label;
    resLabel.className = 'result-label scored';
    resScore.textContent = `${score}/10`;
    fbText.innerHTML = result.feedback;
  }
}

// ── RESULTS ────────────────────────────────────────────
async function showResults() {
  stopTimer();
  loading('Compiling your results...<br>This takes about 15 seconds.');
  try {
    const r = await fetch('/api/grade', { method: 'POST' });
    const data = await r.json();
    doneLoading();
    if (data.error) { alert(data.error); return; }
    renderResults(data);
    show('results-screen');
  } catch (e) {
    doneLoading();
    alert('Results error: ' + e.message);
  }
}

function renderResults(data) {
  // Header
  document.getElementById('results-case-title').textContent = data.case_title;

  // Score ring
  const cls = scoreClass(data.overall_score);
  const ring = document.getElementById('score-ring');
  ring.className = 'score-ring ' + cls;
  ring.textContent = data.overall_score;

  document.getElementById('score-grade').textContent = data.overall_grade;
  document.getElementById('score-verdict').textContent = data.overall_verdict;
  document.getElementById('meta-elapsed').innerHTML = `Time: <strong>${data.elapsed}</strong>`;
  document.getElementById('meta-mcq').innerHTML = `MCQ: <strong>${data.mcq_score}/${data.mcq_total} correct</strong>`;
  document.getElementById('meta-sa').innerHTML = `Short answer avg: <strong>${data.sa_avg}/10</strong>`;

  // Q-by-Q breakdown
  const qaList = document.getElementById('qa-list');
  qaList.innerHTML = '';
  (data.answers || []).forEach(a => {
    const pct = a.type === 'mcq' ? (a.score * 100) : (a.score * 10);
    const scoreClass = pct >= 70 ? 'full' : pct >= 40 ? 'partial' : 'zero';
    const scoreText = a.type === 'mcq' ? (a.is_correct ? '✓ Correct' : '✗ Incorrect') : `${a.score}/10`;

    const item = document.createElement('div');
    item.className = 'qa-item';

    let bodyHtml = '';
    if (a.type === 'mcq') {
      bodyHtml = `
        <div class="qa-answer-label">Your Answer</div>
        <div class="qa-answer-text">${a.selected_text || '(no answer)'}</div>
        ${!a.is_correct ? `<div class="qa-answer-label">Correct Answer</div><div class="qa-answer-text">${a.correct_text}</div>` : ''}
        <div class="qa-feedback">${a.explanation}</div>
      `;
    } else {
      bodyHtml = `
        <div class="qa-answer-label">Your Answer</div>
        <div class="qa-answer-text">${a.answer || '(no answer)'}</div>
        <div class="qa-feedback">${a.feedback}</div>
      `;
    }

    item.innerHTML = `
      <div class="qa-item-header" onclick="toggleQA(this)">
        <div class="qa-item-q">Q${a.question_number} — ${a.prompt.substring(0, 70)}…</div>
        <span class="qa-item-score ${scoreClass}">${scoreText}</span>
        <span style="color:var(--gray);font-size:12px;margin-left:8px;">▾</span>
      </div>
      <div class="qa-item-body">${bodyHtml}</div>
    `;
    qaList.appendChild(item);
  });

  // Strengths
  const sList = document.getElementById('strengths-list');
  sList.innerHTML = '';
  (data.top_strengths || []).forEach(s => {
    const row = document.createElement('div');
    row.className = 'tag-row strength';
    row.innerHTML = `<span class="tag-icon">✓</span>${s}`;
    sList.appendChild(row);
  });

  // Improvements
  const iList = document.getElementById('improvements-list');
  iList.innerHTML = '';
  (data.top_improvements || []).forEach(s => {
    const row = document.createElement('div');
    row.className = 'tag-row improve';
    row.innerHTML = `<span class="tag-icon">→</span>${s}`;
    iList.appendChild(row);
  });

  // Readiness
  document.getElementById('readiness-text').textContent = data.bcg_readiness || '';
}

function toggleQA(header) {
  const body = header.nextElementSibling;
  body.classList.toggle('open');
  const arrow = header.querySelector('span:last-child');
  arrow.textContent = body.classList.contains('open') ? '▴' : '▾';
}

function scoreClass(s) {
  if (s >= 80) return 'strong-pass';
  if (s >= 65) return 'pass';
  if (s >= 50) return 'borderline';
  return 'no-pass';
}

// ── CHAR COUNTER ───────────────────────────────────────
function updateCharCount() {
  const ta = document.getElementById('short-textarea');
  const limit = S.question?.char_limit || 500;
  const len = ta.value.length;
  const counter = document.getElementById('char-counter');
  counter.textContent = `${len} / ${limit}`;
  counter.className = 'char-counter' + (len >= limit ? ' at' : len >= limit * 0.85 ? ' near' : '');
  document.getElementById('submit-btn').disabled = len === 0;
}

// ── INIT ───────────────────────────────────────────────
window.addEventListener('DOMContentLoaded', () => {
  show('intro-screen');

  const ta = document.getElementById('short-textarea');
  if (ta) {
    ta.addEventListener('input', updateCharCount);
    ta.addEventListener('keydown', e => {
      if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) submitAnswer();
    });
  }
});
