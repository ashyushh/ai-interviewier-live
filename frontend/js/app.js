const app = document.querySelector("#app");
const toast = document.querySelector("#toast");
const state = { sessionId: null, profile: null, current: null, report: null };

function showToast(message) {
  toast.textContent = message;
  toast.style.display = "block";
  setTimeout(() => toast.style.display = "none", 4500);
}

async function api(url, options = {}) {
  const response = await fetch(url, options);
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.detail || "Request failed.");
  return data;
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, char => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;" }[char]));
}

function showLanding() {
  app.hidden = true;
  document.querySelector(".ai-topbar").hidden = false;
  document.querySelector("#dashboard-topbar").hidden = true;
  document.querySelector("#auth-page").hidden = true;
  document.querySelector("#landing-page").hidden = false;
  document.body.classList.remove("dashboard-active");
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function showAuth(mode = "login") {
  document.querySelector("#landing-page").hidden = true;
  document.querySelector(".ai-topbar").hidden = true;
  document.querySelector("#dashboard-topbar").hidden = true;
  app.hidden = true;
  document.querySelector("#auth-page").hidden = false;
  document.querySelector("#login-form").hidden = mode !== "login";
  document.querySelector("#signup-form").hidden = mode !== "signup";
  document.querySelector("#login-error").textContent = "";
  document.querySelector("#signup-error").textContent = "";
  window.scrollTo({ top: 0, behavior: "smooth" });
}

async function openDashboard() {
  try {
    const status = await api("/api/v1/auth/me");
    if (!status.authenticated) {
      showAuth("login");
      return;
    }
  } catch (_) {
    showAuth("login");
    return;
  }
  document.querySelector("#landing-page").hidden = true;
  document.querySelector("#auth-page").hidden = true;
  document.querySelector(".ai-topbar").hidden = true;
  app.hidden = false;
  document.body.classList.add("dashboard-active");
  const topbar = document.querySelector("#dashboard-topbar");
  topbar.hidden = false;
  try {
    const status = await api("/api/v1/auth/me");
    const label = status.demo ? "Demo account" : (status.account?.name || status.account?.email || "Account");
    document.querySelector("#dashboard-account-label").textContent = label;
    document.querySelector(".dashboard-account-avatar").textContent = status.demo ? "D" : (status.account?.name?.[0] || "A").toUpper;
  } catch (_) {}
  details();
}

async function enterDemo() {
  try {
    await api("/api/v1/auth/demo", { method: "POST" });
    openDashboard();
  } catch (error) {
    showToast(error.message);
  }
}

function details() {
  app.innerHTML = `<section class="card"><div class="steps"><div class="step">1 Candidate</div><div class="step">2 Resume</div><div class="step">3 Interview</div></div>
    <h1>Candidate details</h1><form id="details-form" class="form-grid">
    <label>Candidate name<input name="candidate_name" maxlength="100" required></label>
    <label>Target role<input name="target_role" maxlength="150" required></label>
    <div class="actions full"><button class="button primary" type="submit">Continue</button></div></form></section>`;
  document.querySelector("#details-form").onsubmit = async event => {
    event.preventEvent && event.preventEvent();
    event.preventDefault();
    const data = Object.fromEntries(new FormData(event.currentTarget));
    data.mode = "text"; data.difficulty = "intermediate"; data.duration_minutes = 15;
    try {
      const created = await api("/api/v1/sessions", { method:"POST", headers:{ "Content-Type":"application/json" }, body:JSON.stringify(data) });
      state.sessionId = created.session_id;
      resumeUpload();
    } catch (error) { showToast(error.message); }
  };
}

function resumeUpload() {
  app.innerHTML = `<section class="card"><div class="steps"><div class="step">1 Candidate</div><div class="step">2 Resume</div><div class="step">3 Interview</div></div>
    <h1>Upload your resume</h1><p>PDF only, up to 5 MB. Text-based PDFs work best; scanned PDFs are not supported in MVP.</p>
    <form id="resume-form"><div class="upload"><input type="file" name="file" accept=".pdf,application/pdf" required></div>
    <label class="privacy"><input type="checkbox" required style="width:auto"> I consent to resume processing for this interview.</label>
    <div class="actions"><button class="button primary" type="submit">Process resume</button></div></form>
    <div id="resume-status" class="status"></div></section>`;
  document.querySelector("#resume-form").onsubmit = async event => {
    event.preventDefault();
    const formData = new FormData(event.currentTarget);
    document.querySelector("#resume-status").textContent = "Extracting and analysing resume...";
    try {
      const data = await api(`/api/v1/sessions/${state.sessionId}/resume`, { method:"POST", body:formData });
      state.profile = data.profile;
      profileView();
    } catch (error) {
      document.querySelector("#resume-status").textContent = "";
      showToast(error.message);
    }
  };
}

function listView(items) {
  if (!items || !items.length) return "<em>Not stated</em>";
  return `<ul>${items.map(item => `<li>${escapeHtml(typeof item === "object" ? item.title || item.qualification || JSON.stringify(item) : item)}</li>`).join("")}</ul>`;
}

function profileView() {
  const p = state.profile || {};
  app.innerHTML = `<section class="card"><h1>Review extracted profile</h1><p>Confirm the information below. Missing facts are not invented.</p>
    <div class="profile">
      <section><strong>Skills</strong>${listView(p.skills)}</section>
      <section><strong>Education</strong>${listView(p.education)}</section>
      <section><strong>Projects</strong>${listView(p.projects)}</section>
      <section><strong>Experience</strong>${listView(p.experience)}</section>
    </div><p class="status">${p.missing_or_unclear?.length ? `Unclear or missing: ${escapeHtml(p.missing_or_unclear.join("; "))}` : "No unclear fields reported."}</p>
    <div class="actions"><button class="button secondary" id="upload-again">Re-upload</button><button class="button primary" id="setup">Continue to setup</button></div></section>`;
  document.querySelector("#upload-again").onclick = resumeUpload;
  document.querySelector("#setup").onclick = setup;
}

function setup() {
  app.innerHTML = `<section class="card"><h1>Interview setup</h1><form id="setup-form" class="form-grid">
    <label>Interview mode<select name="mode"><option value="text">Text interview</option><option value="video">Video interview (provider feature)</option></select></label>
    <label>Difficulty<select name="difficulty"><option value="beginner">Beginner</option><option value="intermediate" selected>Intermediate</option><option value="advanced">Advanced</option></select></label>
    <label class="full">Interview length<select name="duration_minutes"><option value="10">10 minutes</option><option value="15" selected>15 minutes</option><option value="20">20 minutes</option></select></label>
    <div class="actions full"><button class="button primary" type="submit">Start interview</button></div></form>
    <p class="privacy" id="video-note">Text mode is fully supported. Video mode requires Beyond Presence and speech-provider configuration.</p></section>`;
  document.querySelector("#setup-form").onsubmit = async event => {
    event.preventEvent && event.preventEvent();
    event.preventDefault();
    const data = Object.fromEntries(new FormData(event.currentTarget));
    data.duration_minutes = Number(data.duration_minutes);
    try {
      let videoStatus = null;
      if (data.mode === "video") videoStatus = await api("/api/v1/video/status");
      await api(`/api/v1/sessions/${state.sessionId}`, { method:"PUT", headers:{ "Content-Type":"application/json" }, body:JSON.stringify(data) });
      await api(`/api/v1/sessions/${state.sessionId}/plan`, { method:"POST" });
      await api(`/api/v1/sessions/${state.sessionId}/start`, { method:"POST" });
      if (data.mode === "video") {
        videoUnavailable(videoStatus);
      } else {
        interview();
      }
    } catch (error) { showToast(error.message); }
  };
}

function videoUnavailable(status) {
  const configured = Boolean(status?.avatar?.configured);
  app.innerHTML = `<section class="dashboard-card interview-shell">
    <div class="dashboard-heading"><div><span class="dashboard-kicker">VIDEO INTERVIEW</span><h1>Video setup</h1></div></div>
    <div class="conversation-layout">
      <section class="conversation-panel"><div class="priya-profile"><div class="priya-avatar" aria-hidden="true">
        <svg viewBox="0 0 96 96"><rect width="96" height="96" rx="48" fill="#dbeafe"/><circle cx="48" cy="41" r="24" fill="#c98f70"/><path d="M24 42c0-25 11-34 24-34 17 0 27 11 25 34-7-8-13-13-23-17-8 7-18 12-26 17z" fill="#172033"/></svg>
      </div><div><strong>Priya</strong><span>AI Interviewer</span></div></div>
      <div class="conversation-message"><p class="question">${configured ? "Video provider integration is configured, but the live media session has not been enabled in this build." : "Beyond Presence is not configured for this environment."}</p></div></section>
      <section class="conversation-answer"><h2>Continue without video</h2><p>You can complete the same interview plan in text mode. No interview progress or questions have been lost.</p>
      <div class="actions"><button class="button primary" id="video-to-text" type="button">Switch to Text Interview</button></div></section>
    </div>
  </section>`;
  document.querySelector("#video-to-text").onclick = interview;
}

async function interview() {
  app.innerHTML = `<section class="dashboard-card interview-shell"><div class="dashboard-heading"><div><span class="dashboard-kicker">LIVE PRACTICE</span><h1>Text interview</h1></div><span class="dashboard-status"><i></i> Session active</span></div><div id="interview-content">Loading question...</div></section>`;
  await loadQuestion();
}

async function loadQuestion() {
  try {
    state.current = await api(`/api/v1/sessions/${state.sessionId}/current-question`);
    const content = document.querySelector("#interview-content");
    if (state.current.complete) {
      content.innerHTML = `<p>The planned questions are complete.</p><button class="button primary" id="complete">Generate report</button>`;
      document.querySelector("#complete").onclick = completeInterview;
      return;
    }
    const q = state.current.question;
    const progress = state.current.progress;
    content.innerHTML = `<div class="conversation-progress"><span>Question ${progress.current} of ${progress.total}</span><div class="progress"><div style="width:${progress.current / progress.total * 100}%"></div></div></div>
      <div class="conversation-layout">
        <section class="conversation-panel" aria-live="polite">
          <div class="priya-profile">
            <div class="priya-avatar" aria-hidden="true">
              <svg viewBox="0 0 96 96" role="img" aria-label="Priya, AI interviewer">
                <defs><clipPath id="priyaClip"><rect width="96" height="96" rx="48"/></clipPath></defs>
                <g clip-path="url(#priyaClip)">
                  <rect width="96" height="96" fill="#dbeafe"/>
                  <path d="M19 96c3-23 13-37 29-37s26 14 29 37" fill="#2563eb"/>
                  <ellipse cx="48" cy="41" rx="24" ry="28" fill="#c98f70"/>
                  <path d="M24 42c0-25 11-34 27-34 17 0 27 11 25 34-7-8-13-13-23-17-8 7-18 12-29 17z" fill="#172033"/>
                  <path d="M24 42c1 19 8 30 24 30 15 0 23-12 24-30-6-3-10-7-13-12-9 8-20 12-35 12z" fill="#c98f70"/>
                  <circle cx="39" cy="43" r="2" fill="#172033"/><circle cx="57" cy="43" r="2" fill="#172033"/>
                  <path d="M40 56c5 4 11 4 16 0" fill="none" stroke="#7a3f32" stroke-width="2" stroke-linecap="round"/>
                  <path d="M24 42c-2-19 8-34 24-34 15 0 26 12 24 34" fill="none" stroke="#172033" stroke-width="8" stroke-linecap="round"/>
                </g>
              </svg>
              <i></i>
            </div>
            <div><strong>Priya</strong><span>AI Interviewer</span></div>
          </div>
          <div class="conversation-message">
            <div class="typing-state" id="priya-typing"><span>Priya is typing</span><b></b><b></b><b></b></div>
            <p class="question" id="priya-question" hidden>${escapeHtml(q.question_text)}</p>
          </div>
        </section>
        <form id="answer-form" class="conversation-answer"><label for="candidate-answer">Your answer</label><textarea id="candidate-answer" name="answer" maxlength="5000" required disabled></textarea>
          <div class="actions"><button class="button secondary" type="button" id="end">End interview</button><button class="button primary" type="submit" disabled>Submit answer</button></div></form>
      </div>`;
    setTimeout(() => {
      const typing = document.querySelector("#priya-typing");
      const question = document.querySelector("#priya-question");
      if (typing) typing.hidden = true;
      if (question) question.hidden = false;
      const textarea = document.querySelector("#candidate-answer");
      const submit = document.querySelector("#answer-form button[type='submit']");
      if (textarea) textarea.disabled = false;
      if (submit) submit.disabled = false;
    }, 1400);
    document.querySelector("#answer-form").onsubmit = async event => {
      event.preventDefault();
      const answer = new FormData(event.currentTarget).get("answer").trim();
      try {
        await api(`/api/v1/sessions/${state.sessionId}/answers`, { method:"POST", headers:{ "Content-Type":"application/json" }, body:JSON.stringify({ question_id:q.id, answer_text:answer, input_mode:"typed" }) });
        await api(`/api/v1/sessions/${state.sessionId}/next`, { method:"POST" });
        await loadQuestion();
      } catch (error) { showToast(error.message); }
    };
    document.querySelector("#end").onclick = completeInterview;
  } catch (error) { showToast(error.message); }
}

async function completeInterview() {
  try {
    state.report = await api(`/api/v1/sessions/${state.sessionId}/complete`, { method:"POST" });
    resultView();
  } catch (error) { showToast(error.message); }
}

function resultView() {
  const r = state.report;
  const categories = Object.entries(r.category_scores).map(([name, score]) => `<div class="score-card"><strong>${escapeHtml(name)}</strong><div>${score}</div></div>`).join("");
  app.innerHTML = `<section class="card"><h1>Interview report</h1><p>${escapeHtml(r.candidate_name)} · ${escapeHtml(r.target_role)} · ${escapeHtml(r.completion_status)}</p>
    <div class="score">${r.overall_score}</div><p>Overall score out of 100</p>
    <div class="score-grid">${categories || '<div class="score-card">No category scores</div>'}</div>
    <div class="feedback"><section><h2>Strengths</h2>${r.strengths.length ? r.strengths.map(x=>`<p>${escapeHtml(x)}</p>`).join("") : "<p>None identified.</p>"}</section>
    <section><h2>Improvement areas</h2>${r.improvement_areas.length ? r.improvement_areas.map(x=>`<p>${escapeHtml(x)}</p>`).join("") : "<p>None identified.</p>"}</section></div>
    <h2>Question review</h2>${r.questions.map((q,i)=>`<div class="review"><strong>${i+1}. ${escapeHtml(q.question)}</strong><p>${escapeHtml(q.answer)}</p><small>Answer score: ${q.answer_score}</small></div>`).join("")}
    <p class="privacy">${escapeHtml(r.overall_assessment)}</p>
    <div class="actions"><a class="button secondary" href="/api/v1/sessions/${state.sessionId}/report.pdf" target="_blank">Download PDF</a><button class="button primary" id="retake">Take another interview</button><button class="button danger" id="delete">Delete session</button></div></section>`;
  document.querySelector("#retake").onclick = details;
  document.querySelector("#delete").onclick = async () => {
    if (!confirm("Delete this session and associated files?")) return;
    await api(`/api/v1/sessions/${state.sessionId}`, { method:"DELETE" });
    state.sessionId = null;
    showLanding();
  };
}

document.querySelector(".brand").onclick = event => { event.preventDefault(); showLanding(); };
document.querySelector("#dashboard-home").onclick = event => { event.preventEvent && event.preventEvent(); event.preventDefault(); showLanding(); };
document.querySelector("#dashboard-account-button").onclick = () => {
  const menu = document.querySelector("#dashboard-account-menu");
  const hidden = menu.hidden;
  menu.hidden = !hidden;
  document.querySelector("#dashboard-account-button").setAttribute("aria-expanded", String(hidden));
};
document.querySelector("#dashboard-logout").onclick = async () => {
  try { await api("/api/v1/auth/logout", { method:"POST" }); } catch (_) {}
  showLanding();
};
document.querySelectorAll("[data-dashboard]").forEach(button => button.addEventListener("click", openDashboard));
document.querySelectorAll("[data-demo]").forEach(button => button.addEventListener("click", enterDemo));
document.querySelectorAll("[data-auth]").forEach(button => button.addEventListener("click", () => showAuth(button.dataset.auth)));
document.querySelector(".ai-auth-close").onclick = showLanding;

document.querySelector("#login-form").onsubmit = async event => {
  event.preventDefault();
  const payload = Object.fromEntries(new FormData(event.currentTarget));
  const errorNode = document.querySelector("#login-error");
  errorNode.textContent = "";
  try {
    await api("/api/v1/auth/login", { method:"POST", headers:{ "Content-Type":"application/json" }, body:JSON.stringify(payload) });
    openDashboard();
  } catch (error) {
    errorNode.textContent = error.message;
  }
};

document.querySelector("#signup-form").onsubmit = async event => {
  event.preventDefault();
  const payload = Object.fromEntries(new FormData(event.currentTarget));
  const errorNode = document.querySelector("#signup-error");
  errorNode.textContent = "";
  try {
    await api("/api/v1/auth/signup", { method:"POST", headers:{ "Content-Type":"application/json" }, body:JSON.stringify(payload) });
    openDashboard();
  } catch (error) {
    errorNode.textContent = error.message;
  }
};
showLanding();
